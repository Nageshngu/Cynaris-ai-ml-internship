from concurrent.futures import ThreadPoolExecutor
from threading import Lock
from uuid import uuid4
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from config import has_llm_key
from crew import run_market_research
from utils.report_utils import save_report

app = FastAPI(title="CrewAI Market Research API", version="1.0.0",
              description="Researcher → Analyst → Writer multi-agent workflow.")
executor = ThreadPoolExecutor(max_workers=2)
jobs = {}
lock = Lock()

class ResearchRequest(BaseModel):
    topic: str = Field(min_length=3, max_length=300)

def execute_job(job_id, topic):
    try:
        result = run_market_research(topic)
        report_path = save_report(topic, result)
        with lock:
            jobs[job_id].update(status="completed", report=str(report_path), result=result)
    except Exception as exc:
        with lock:
            jobs[job_id].update(status="failed", error=str(exc))

@app.get("/")
def root():
    return {"service": "CrewAI Market Research API", "docs": "/docs", "health": "/health"}

@app.get("/health")
def health():
    return {"status": "ok", "llm_configured": has_llm_key()}

@app.post("/run-crew", status_code=202)
def run_crew(request: ResearchRequest):
    if not has_llm_key():
        raise HTTPException(status_code=503, detail="OPENAI_API_KEY is not configured.")
    job_id = str(uuid4())
    with lock:
        jobs[job_id] = {"task_id": job_id, "topic": request.topic, "status": "queued"}
    executor.submit(execute_job, job_id, request.topic)
    return {"task_id": job_id, "status": "queued", "status_url": f"/tasks/{job_id}"}

@app.get("/tasks/{task_id}")
def get_task(task_id: str):
    with lock:
        item = jobs.get(task_id)
        if item is None:
            raise HTTPException(status_code=404, detail="Task not found.")
        return dict(item)

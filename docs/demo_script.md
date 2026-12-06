# Five-Minute Demo Script

Before recording: install dependencies, configure your API key in `.env` (do not show it), run a real topic, and confirm a report is generated.

**0:00–0:30 — Introduction**  
"My project is a Multi-Agent Market Research System built using CrewAI. It uses three specialised agents to automate market research report generation."

**0:30–1:15 — Architecture**  
"The Researcher gathers information and sources. The Analyst identifies trends, competitors, SWOT, opportunities and risks. The Writer prepares the final report. CrewAI executes tasks sequentially and passes earlier outputs as context."

**1:15–2:45 — CLI demo**  
Run `python main.py --topic "Electric vehicle market in India"`. Show the actual agent logs and generated report under `reports/`.

**2:45–3:45 — Report walkthrough**  
Show executive summary, market overview, competitors, trends, SWOT, recommendations and references. Explain that facts and URLs need verification.

**3:45–4:35 — API demo**  
Run `uvicorn app:app --reload`, open `/docs`, show `/health`, submit a topic to `/run-crew`, then poll `/tasks/{task_id}`.

**4:35–5:00 — Conclusion**  
"The project demonstrates role-based collaboration, sequential orchestration, optional search integration and API access. Future improvements include source verification, human review and persistent task storage."

Never show API keys or claim an unverified run succeeded.

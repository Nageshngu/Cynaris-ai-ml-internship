# Architecture

The user submits a topic through the CLI or FastAPI. CrewAI runs three agents sequentially:
1. Researcher gathers market evidence and source URLs (optional Serper search).
2. Analyst interprets evidence, trends, competitors, SWOT, opportunities and risks.
3. Writer creates a structured Markdown report saved under `reports/`.

The analyst receives the research task as context; the writer receives both earlier tasks as context.

API endpoints:
- `GET /health`: service status and LLM-key configuration.
- `POST /run-crew`: starts a background run and returns a task ID.
- `GET /tasks/{task_id}`: returns job status and result.

Security and limitations: API keys stay in `.env` (excluded from Git). Task state is in memory and clears on restart. Production improvements include persistent storage, authentication, rate limiting, queue workers, logging and source validation.

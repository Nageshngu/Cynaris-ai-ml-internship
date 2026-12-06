# Project Summary — Multi-Agent System with CrewAI

**Student name:** [Enter your name]  
**Roll number:** [Enter roll number]  
**Repository URL:** [Paste your actual GitHub URL]  
**Demo video:** [Paste your actual demo link]

## Objective
Build a multi-agent AI system that automates market research report preparation by dividing work among specialised agents.

## Agents
- **Researcher:** investigates the market, customer segments, competitors, trends and source references.
- **Analyst:** interprets findings, identifies trends, performs SWOT analysis and highlights opportunities and risks.
- **Writer:** creates a structured report with recommendations and references.

## Technology
Python, CrewAI, CrewAI Tools, FastAPI, Pydantic, python-dotenv and pytest. Optional live search uses Serper. The LLM provider is configured through environment variables.

## Workflow
The user submits a market topic through CLI or API. CrewAI orchestrates three tasks sequentially. The researcher creates an evidence brief, the analyst interprets it, and the writer generates a Markdown report saved in `reports/`.

## Features
Three role-specialised agents; sequential task orchestration; task-context sharing; optional web search; CLI; FastAPI health/run/status endpoints; Markdown report generation; automated tests.

## Testing evidence
**Test command:** `pytest -q`  
**Actual test result:** [Run and enter the real result]  
**Topic actually tested:** [Enter topic]  
**Generated report filename:** [Enter filename]  
**Screenshots:** [Attach actual setup, run, output and API screenshots]

Do not claim tests, searches, accuracy or deployment unless personally run and verified.

## Limitations
Output depends on the LLM and search coverage. Generated claims may be inaccurate and sources must be checked. Search requires a Serper API key. Task tracking is in memory.

## Conclusion
The project demonstrates role-based AI collaboration and sequential orchestration to automate a business research workflow. Future work includes source validation, human review, persistent task storage and PDF export.

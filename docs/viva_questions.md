# Viva Questions and Answers

1. **What is CrewAI?** A framework for orchestrating role-based AI agents that collaborate on tasks.
2. **What is a multi-agent system?** Multiple specialised agents work together on a larger problem.
3. **Why three agents?** Research, analysis and writing are distinct tasks requiring different skills.
4. **What is an Agent?** A worker defined by role, goal, backstory and optional tools.
5. **What is a Task?** A unit of work with a description, expected output and assigned agent.
6. **What is sequential processing?** Tasks execute in order and later tasks can use earlier outputs as context.
7. **Researcher role?** Gather market information, competitors, trends and sources.
8. **Analyst role?** Interpret evidence, identify patterns, evaluate competitors and perform SWOT.
9. **Writer role?** Produce the final readable report with caveats and references.
10. **What are tools?** External capabilities agents can use, such as web search.
11. **Why FastAPI?** It exposes the workflow over HTTP and provides interactive API docs.
12. **What does /run-crew do?** Starts a run in a background worker and returns a task ID.
13. **Why a task ID?** Research can take time, so clients poll the status endpoint.
14. **How are keys protected?** Environment variables in `.env`, excluded from Git.
15. **Limitations?** LLM hallucinations, incomplete search, API cost/latency and in-memory jobs.
16. **Future improvements?** Source verification, human approval, persistent storage, authentication and PDF export.
17. **How to evaluate output?** Verify factual accuracy, sources, completeness, relevance and clarity.
18. **Is this a predictive ML model?** No. It is an LLM-powered agent orchestration application, not a supervised model trained on labelled data.

# CrewAI Multi-Agent Market Research System

A Python-based multi-agent market research application built using **CrewAI, Ollama, and FastAPI**. It uses three specialized AI agents to research a given topic, analyze market information, and generate a structured Markdown report.

## Features

- **Market Researcher:** Collects market information, search-result snippets, and source URLs.
- **Market Analyst:** Analyzes market trends, customer segments, competitors, opportunities, risks, and SWOT.
- **Report Writer:** Generates a structured Markdown market research report.
- **Local LLM:** Uses Ollama with the `llama3.2:3b` model.
- **Web Search:** Uses DDGS for web search.
- **FastAPI Backend:** Provides API endpoints to run research tasks and check their status.
- **CLI Support:** Allows users to start research directly from the terminal.
- **Automated Tests:** Includes tests for API functionality and report utilities.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| CrewAI | Multi-agent orchestration |
| Ollama | Local language model |
| Llama 3.2 3B | AI model |
| DDGS | Web search |
| FastAPI | Backend API |
| Uvicorn | API server |
| Pytest | Automated testing |

## Project Architecture

The application follows a sequential multi-agent workflow:

1. User provides a market research topic.
2. Researcher gathers relevant search results.
3. Analyst evaluates the collected information.
4. Writer generates the final Markdown report.
5. The report is saved in the `reports/` directory.

**Workflow:**

User Topic → Market Researcher → Market Analyst → Report Writer → Markdown Report

## Project Structure

```text
crewai_market_research/
│
├── agents.py
├── tasks.py
├── crew.py
├── main.py
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── sample_topics.csv
│
├── docs/
│   ├── architecture.md
│   ├── demo_script.md
│   ├── project_summary.md
│   └── viva_questions.md
│
├── reports/
│   └── .gitkeep
│
├── tests/
│   ├── test_api.py
│   └── test_report_utils.py
│
├── tools/
│   ├── __init__.py
│   └── search_tool.py
│
└── utils/
    ├── __init__.py
    └── report_utils.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/MADHANRAJKR/crewAi-market-research-system.git
cd crewAi-market-research-system
```

### 2. Create a virtual environment

```powershell
py -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Set up Ollama

Install Ollama from:

https://ollama.com/

Download the model:

```powershell
ollama pull llama3.2:3b
```

Verify the model:

```powershell
ollama list
```

The application is configured to use:

```text
ollama/llama3.2:3b
```

Make sure the Ollama service is running before starting the application.

## Running the Application

### Command-Line Interface

Run market research using:

```powershell
python main.py --topic "Artificial Intelligence Market in India"
```

You can replace the topic with another market research subject.

### FastAPI Backend

Start the API server:

```powershell
uvicorn app:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

### API Endpoints

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Application information |
| `/health` | GET | Health check |
| `/run-crew` | POST | Start a market research task |
| `/tasks/{task_id}` | GET | Check task status and result |

Example request:

```json
{
  "topic": "Artificial Intelligence Market in India"
}
```

The API returns a task ID that can be used to check the task's progress and final result.

## Generated Reports

Reports are generated in Markdown format and saved in:

```text
reports/
```

Example:

```text
artificial-intelligence-market-in-india.md
```

Generated reports are excluded from Git tracking by `.gitignore`.

## Running Tests

Execute the automated test suite:

```powershell
pytest -q
```

The tests cover API functionality and report utility functions. They do not require paid LLM API calls.

## Limitations

- The quality of generated reports depends on the language model and available search results.
- DDGS search results are snippets and should not automatically be treated as verified source content.
- Market statistics, competitor information, and references should be independently checked before using a report for academic or business decisions.
- The application uses in-memory task tracking, so task history is cleared when the API process restarts.
- The local Llama 3.2 3B model may produce inaccurate or incomplete analysis.

## Future Improvements

- Improve search-result relevance and source verification.
- Add better validation of market statistics and references.
- Improve report quality and formatting.
- Add persistent task storage.
- Add automated GitHub Actions testing.
- Improve the web interface for submitting and tracking research tasks.

## Author

**Madhan Raj K R**

GitHub: https://github.com/MADHANRAJKR

## Disclaimer

This project is an educational prototype demonstrating multi-agent AI orchestration using CrewAI. Generated content may contain errors or unsupported claims. Always verify important facts and sources independently before relying on the reports.
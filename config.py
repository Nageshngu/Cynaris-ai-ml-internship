
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
REPORTS_DIR = Path(os.getenv("REPORTS_DIR", BASE_DIR / "reports"))
REPORTS_DIR.mkdir(parents=True, exist_ok=True)


def get_llm_model():
    return os.getenv("OLLAMA_MODEL", "ollama/llama3.2:3b")


def has_llm_key():
    return True

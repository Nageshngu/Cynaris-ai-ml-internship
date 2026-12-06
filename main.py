import argparse
from config import has_llm_key
from crew import run_market_research
from utils.report_utils import save_report

def main():
    parser = argparse.ArgumentParser(description="Generate a market research report with CrewAI.")
    parser.add_argument("--topic", required=True)
    args = parser.parse_args()
    if not has_llm_key():
        raise SystemExit("OPENAI_API_KEY is missing. Copy .env.example to .env and add your key.")
    print(f"Starting 3-agent research: {args.topic}")
    result = run_market_research(args.topic)
    print(f"Report saved: {save_report(args.topic, result)}")

if __name__ == "__main__":
    main()

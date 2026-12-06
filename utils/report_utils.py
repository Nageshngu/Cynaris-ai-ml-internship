
import re
from datetime import datetime
from config import REPORTS_DIR


def safe_filename(topic):
    slug = re.sub(
        r"[^a-zA-Z0-9]+",
        "-",
        topic.strip().lower()
    ).strip("-")

    return (slug[:60] or "market-research") + ".md"


def save_report(topic, content):
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    path = REPORTS_DIR / safe_filename(topic)

    generated_at = datetime.now().astimezone().isoformat(
        timespec="minutes"
    )

    header = (
        f"# Market Research Report: {topic}\n\n"
        f"_Generated: {generated_at}_\n\n"
    )

    path.write_text(
        header + content.strip() + "\n",
        encoding="utf-8"
    )

    return path

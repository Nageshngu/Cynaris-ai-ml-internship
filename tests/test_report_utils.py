from utils.report_utils import safe_filename

def test_safe_filename():
    name = safe_filename("EV Market: India / 2026")
    assert name.endswith(".md") and "/" not in name and ":" not in name

def test_empty_filename():
    assert safe_filename("!!!") == "market-research.md"

import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def test_report_exists():
    """The agent produced a report file."""
    assert REPORT_PATH.exists(), "no report.json found"


def test_report_values():
    """The report's stats match the actual contents of access.log."""
    report = json.loads(REPORT_PATH.read_text())
    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"

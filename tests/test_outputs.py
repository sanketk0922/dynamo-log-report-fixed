import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "missing /app/report.json"
    try:
        return json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json must contain valid JSON") from exc


def test_total_requests():
    """Criterion 1: total_requests is the number of non-empty access log lines."""
    report = load_report()
    assert report.get("total_requests") == 6


def test_unique_ips():
    """Criterion 2: unique_ips is the number of distinct client IP addresses."""
    report = load_report()
    assert report.get("unique_ips") == 3


def test_top_path():
    """Criterion 3: top_path is the most frequently requested path."""
    report = load_report()
    assert report.get("top_path") == "/index.html"

import json
from pathlib import Path


def test_report_exists():
    """The agent must write /app/report.json."""
    assert Path("/app/report.json").exists(), "report.json not found"


def test_report_schema():
    """report.json contains the required keys total_requests, unique_ips, and top_path."""
    data = json.loads(Path("/app/report.json").read_text())
    assert {"total_requests", "unique_ips", "top_path"} <= data.keys()


def test_total_requests():
    """total_requests equals the number of non-empty lines in the access log."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["total_requests"] == 6


def test_unique_ips():
    """unique_ips equals the count of distinct client IP addresses."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["unique_ips"] == 3


def test_top_path():
    """top_path is the most frequently requested URL path."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["top_path"] == "/index.html"

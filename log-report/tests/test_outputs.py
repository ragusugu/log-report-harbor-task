import json
from pathlib import Path

import pytest


REPORT_PATH = Path("/app/report.json")
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}


@pytest.fixture(scope="module")
def report():
    assert REPORT_PATH.is_file(), "expected /app/report.json to be a regular file"

    try:
        contents = REPORT_PATH.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        pytest.fail(f"report.json is not valid UTF-8: {exc}")

    try:
        parsed = json.loads(contents)
    except json.JSONDecodeError as exc:
        pytest.fail(f"report.json is not valid JSON: {exc}")

    assert isinstance(parsed, dict), "report.json must contain a JSON object"
    return parsed


def test_report_schema(report):
    """The report has exactly the documented keys and value types."""
    assert set(report) == EXPECTED_KEYS
    assert type(report["total_requests"]) is int
    assert type(report["unique_ips"]) is int
    assert type(report["top_path"]) is str


def test_report_values(report):
    """The report contains the values computed from the supplied access log."""
    assert report == {
        "total_requests": 6,
        "unique_ips": 3,
        "top_path": "/index.html",
    }

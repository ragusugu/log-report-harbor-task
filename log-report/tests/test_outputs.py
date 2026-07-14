import json
from pathlib import Path

import pytest


REPORT_PATH = Path("/app/report.json")
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}


@pytest.fixture(scope="module")
def report():
    return json.loads(REPORT_PATH.read_text(encoding="utf-8"))


def test_success_criterion_1_report_is_valid_json_object():
    """Success criterion 1: report.json exists and contains a valid JSON object."""
    assert REPORT_PATH.is_file(), "/app/report.json does not exist"

    try:
        parsed = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        pytest.fail(f"report.json is not valid UTF-8 JSON: {exc}")

    assert isinstance(parsed, dict), "report.json must contain a JSON object"


def test_success_criterion_2_exact_keys(report):
    """Success criterion 2: the report contains exactly the three required keys."""
    assert set(report) == EXPECTED_KEYS


def test_success_criterion_3_total_requests(report):
    """Success criterion 3: total_requests is the correct integer count."""
    assert type(report["total_requests"]) is int
    assert report["total_requests"] == 6


def test_success_criterion_4_unique_ips(report):
    """Success criterion 4: unique_ips is the correct integer count."""
    assert type(report["unique_ips"]) is int
    assert report["unique_ips"] == 3


def test_success_criterion_5_top_path(report):
    """Success criterion 5: top_path is the correct string value."""
    assert type(report["top_path"]) is str
    assert report["top_path"] == "/index.html"

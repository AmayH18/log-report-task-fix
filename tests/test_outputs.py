import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_saved_at_expected_path():
    """Criterion: 'Save the JSON object to /app/report.json so it can be reviewed.'"""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"


def test_total_requests_correct():
    """Criterion: 'total_requests: total number of log lines (requests) in the file'"""
    data = _load_report()
    assert data.get("total_requests") == EXPECTED_TOTAL_REQUESTS, \
        f"expected total_requests={EXPECTED_TOTAL_REQUESTS}, got {data.get('total_requests')}"


def test_unique_ips_correct():
    """Criterion: 'unique_ips: count of distinct client IP addresses'"""
    data = _load_report()
    assert data.get("unique_ips") == EXPECTED_UNIQUE_IPS, \
        f"expected unique_ips={EXPECTED_UNIQUE_IPS}, got {data.get('unique_ips')}"


def test_top_path_correct():
    """Criterion: 'top_path: the request path ... that appears most often'"""
    data = _load_report()
    assert data.get("top_path") == EXPECTED_TOP_PATH, \
        f"expected top_path={EXPECTED_TOP_PATH!r}, got {data.get('top_path')!r}"
import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Golden values computed from environment/access.log (baked into the image).
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    return json.loads(REPORT.read_text())


def test_report_exists_and_valid_json():
    """Criterion 1: /app/report.json exists and contains a valid JSON object."""
    assert REPORT.exists(), "no /app/report.json found"
    data = _load_report()
    assert isinstance(data, dict), "report.json is not a JSON object"


def test_report_has_exact_keys():
    """Criterion 2: the object has exactly total_requests, unique_ips, top_path."""
    data = _load_report()
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"unexpected keys: {sorted(data.keys())}"
    )


def test_total_requests():
    """Criterion 3: total_requests equals the number of non-empty request lines."""
    data = _load_report()
    assert data["total_requests"] == EXPECTED_TOTAL_REQUESTS


def test_unique_ips():
    """Criterion 4: unique_ips equals the number of distinct client IP addresses."""
    data = _load_report()
    assert data["unique_ips"] == EXPECTED_UNIQUE_IPS


def test_top_path():
    """Criterion 5: top_path equals the most frequently requested path."""
    data = _load_report()
    assert data["top_path"] == EXPECTED_TOP_PATH

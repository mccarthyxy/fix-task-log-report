import json
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")


def _load_report():
    return json.loads(REPORT.read_text())


def _log_lines():
    return [ln for ln in LOG.read_text().splitlines() if ln.strip()]


def test_report_is_valid_json():
    """instruction.md criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT.exists(), "no report.json found at /app/report.json"
    data = _load_report()
    assert isinstance(data, dict)


def test_total_requests():
    """instruction.md criterion 2: total_requests equals the number of non-blank log lines."""
    data = _load_report()
    expected = len(_log_lines())
    assert data.get("total_requests") == expected, (
        f"expected total_requests={expected}, got {data.get('total_requests')}"
    )


def test_unique_ips():
    """instruction.md criterion 3: unique_ips equals the number of distinct client IPs."""
    data = _load_report()
    expected = len({ln.split()[0] for ln in _log_lines()})
    assert data.get("unique_ips") == expected, (
        f"expected unique_ips={expected}, got {data.get('unique_ips')}"
    )


def test_top_path():
    """instruction.md criterion 4: top_path equals the most frequently requested path."""
    import re
    from collections import Counter

    counts = Counter()
    for ln in _log_lines():
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', ln)
        if m:
            counts[m.group(1)] += 1
    expected = counts.most_common(1)[0][0]

    data = _load_report()
    assert data.get("top_path") == expected, (
        f"expected top_path={expected!r}, got {data.get('top_path')!r}"
    )

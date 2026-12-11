from baseline_main import (
    CVES,
    count_by_vendor,
    kev_ids_sorted_by_score,
    severity,
)


def test_severity_none_and_zero():
    assert severity(None) == "Unknown"
    assert severity(0.0) == "None"


def test_severity_low_edges():
    assert severity(0.1) == "Low"
    assert severity(3.9) == "Low"


def test_severity_medium_edges():
    assert severity(4.0) == "Medium"
    assert severity(6.9) == "Medium"


def test_severity_high_edges():
    assert severity(7.0) == "High"
    assert severity(8.9) == "High"


def test_severity_critical_edges():
    assert severity(9.0) == "Critical"
    assert severity(10.0) == "Critical"


def test_count_by_vendor():
    assert count_by_vendor(CVES) == {"acme": 2, "globex": 2, "initech": 1}


def test_kev_ids_sorted_by_score():
    assert kev_ids_sorted_by_score(CVES) == [
        "CVE-2024-0001",
        "CVE-2024-0005",
        "CVE-2024-0004",
    ]


def test_empty_lists():
    assert count_by_vendor([]) == {}
    assert kev_ids_sorted_by_score([]) == []


def test_kev_ids_sorted_by_score_with_min_score():
    assert kev_ids_sorted_by_score(CVES, min_score=5.0) == ["CVE-2024-0001"]
    assert kev_ids_sorted_by_score(CVES) == [
        "CVE-2024-0001",
        "CVE-2024-0005",
        "CVE-2024-0004",
    ]
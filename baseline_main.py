CVES = [
    {"id": "CVE-2024-0001", "cvss": 9.8, "vendor": "acme", "kev": True},
    {"id": "CVE-2024-0002", "cvss": 5.3, "vendor": "globex", "kev": False},
    {"id": "CVE-2024-0003", "cvss": 7.5, "vendor": "acme", "kev": False},
    {"id": "CVE-2024-0004", "cvss": None, "vendor": "initech", "kev": True},
    {"id": "CVE-2024-0005", "cvss": 4.0, "vendor": "globex", "kev": True},
]


def severity(score):
    if score is None:
        return "Unknown"
    elif score == 0.0:
        return "None"
    elif 0.1 <= score <= 3.9:
        return "Low"
    elif 4.0 <= score <= 6.9:
        return "Medium"
    elif 7.0 <= score <= 8.9:
        return "High"
    elif 9.0 <= score <= 10.0:
        return "Critical"


def count_by_vendor(cves):
    result = {}
    for x in cves:
        vendor = x["vendor"]
        result[vendor] = result.get(vendor, 0) + 1
    return result


def kev_ids_sorted_by_score(cves, min_score: float = 0.0):
    kev_items = [
        x
        for x in cves
        if x["kev"]
        and (
            (x["cvss"] is not None and x["cvss"] >= min_score)
            or (x["cvss"] is None and min_score <= 0)
        )
    ]
    sorted_items = sorted(
        kev_items,
        key=lambda item: item["cvss"] if item["cvss"] is not None else -1,
        reverse=True,
    )
    return [x["id"] for x in sorted_items]


def main():
    for x in CVES:
        score_str = x["cvss"] if isinstance(x.get("cvss"), (int, float)) else "N/A"
        kev_str = "KEV" if x["kev"] else "-"
        print(f"{x['id']} | {score_str} | {severity(x['cvss'])} | {kev_str}")

        
if __name__ == "__main__":
    main()
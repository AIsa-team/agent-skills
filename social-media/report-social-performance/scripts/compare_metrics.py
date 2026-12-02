"""Calculate period comparisons from the data object returned by AIsa's dashboard."""

import argparse
import json
import math
from pathlib import Path


def metric_value(values, key):
    value = values.get(key)
    if value is None:
        return None
    if type(value) not in (float, int) or not math.isfinite(value):
        raise ValueError(f"Invalid numeric metric: {key}")
    return value


def compare_metrics(dashboard):
    if not isinstance(dashboard, dict) or not isinstance(dashboard.get("totals"), dict):
        raise ValueError("Expected a dashboard response containing totals")
    current = dashboard["totals"]
    previous = dashboard.get("previousTotals")
    if previous is None:
        previous = {}
    if not isinstance(previous, dict):
        raise ValueError("Expected previousTotals to be an object")
    rows = []
    for metric in ("views", "reach", "impressions", "clicks", "likes", "comments",
                   "shares", "saves", "engagementRate"):
        if metric not in current and metric not in previous:
            continue
        value = metric_value(current, metric)
        baseline = metric_value(previous, metric)
        delta = None if value is None or baseline is None else value - baseline
        is_rate = metric == "engagementRate"
        row = {"metric": metric, "current": value, "previous": baseline,
               "change": None if delta is None else round(delta, 4),
               "changeUnit": "percentage points" if is_rate else "count"}
        if not is_rate:
            row["relativeChangePercent"] = (
                round(100 * delta / baseline, 2) if delta is not None and baseline > 0 else None
            )
        rows.append(row)
    return {"dateRange": dashboard.get("dateRange"), "dataAsOf": dashboard.get("dataAsOf"),
            "metrics": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dashboard", type=Path, help="JSON data object, without the MCP envelope")
    args = parser.parse_args()
    try:
        result = compare_metrics(json.loads(args.dashboard.read_text(encoding="utf-8")))
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

"""Locate observed retention changes and join overlapping caption cues for an owned video."""

import argparse
import json
import math
from pathlib import Path


def number(value):
    return type(value) in (int, float) and math.isfinite(value)


def align_retention(retention, captions=None):
    if not isinstance(retention, dict) or not isinstance(retention.get("retentionCurve"), list):
        raise ValueError("Expected a retention response containing retentionCurve")
    cues = []
    if captions is not None:
        if not isinstance(captions, dict) or not isinstance(captions.get("cues"), list):
            raise ValueError("Expected captions with timed JSON cues")
        for key in ("accountId", "videoId"):
            if not retention.get(key) or captions.get(key) != retention[key]:
                raise ValueError(f"Retention and captions must identify the same {key}")
        cues = captions["cues"]
        if any(not isinstance(c, dict) or not number(c.get("start")) or not number(c.get("end"))
               or c["start"] > c["end"] or not isinstance(c.get("text"), str) for c in cues):
            raise ValueError("Invalid timed caption")
    duration = retention.get("durationSeconds")
    if duration is not None and (not number(duration) or duration <= 0):
        raise ValueError("durationSeconds must be positive or null")
    curve = retention["retentionCurve"]
    for point in curve:
        if not isinstance(point, dict) or not number(point.get("elapsedVideoTimeRatio")):
            raise ValueError("Missing or invalid video position")
        if not 0 <= point["elapsedVideoTimeRatio"] <= 1:
            raise ValueError("Video positions must be fractions between zero and one")
        ratio = point.get("audienceWatchRatio")
        if ratio is not None and (not number(ratio) or ratio < 0):
            raise ValueError("Invalid audienceWatchRatio")

    drops = []
    rises = []
    ordered = sorted(curve, key=lambda p: p["elapsedVideoTimeRatio"])
    for before, after in zip(ordered, ordered[1:]):
        start, end = before["elapsedVideoTimeRatio"], after["elapsedVideoTimeRatio"]
        if start == end:
            raise ValueError("Two curve points have the same position")
        first, last = before.get("audienceWatchRatio"), after.get("audienceWatchRatio")
        if first is None or last is None or last == first:
            continue
        delta = round(100 * abs(last - first), 4)
        measure = "dropPercentagePoints" if last < first else "risePercentagePoints"
        row = {"fromRatio": start, "toRatio": end, measure: delta}
        if duration is not None:
            left, right = start * duration, end * duration
            row.update(fromSeconds=round(left, 3), toSeconds=round(right, 3))
            if captions is not None:
                row["cues"] = [c["text"] for c in cues if c["start"] < right and c["end"] > left]
        if last < first:
            drops.append(row)
        else:
            rises.append(row)
    return {"accountId": retention.get("accountId"), "videoId": retention.get("videoId"),
            "dateRange": retention.get("dateRange"), "note": retention.get("note"),
            "provisionalSince": retention.get("provisionalSince"),
            "drops": sorted(drops, key=lambda v: -v["dropPercentagePoints"]),
            "rises": sorted(rises, key=lambda v: -v["risePercentagePoints"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("retention", type=Path, help="Retention response data as JSON")
    parser.add_argument("captions", type=Path, nargs="?", help="Optional JSON response with timed cues")
    args = parser.parse_args()
    try:
        retention = json.loads(args.retention.read_text(encoding="utf-8"))
        captions = json.loads(args.captions.read_text(encoding="utf-8")) if args.captions else None
        result = align_retention(retention, captions)
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

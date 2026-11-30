import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from align_retention import align_retention


class RetentionTests(unittest.TestCase):
    def setUp(self):
        self.curve = {"accountId": "a", "videoId": "v", "durationSeconds": 100,
                      "retentionCurve": [{"elapsedVideoTimeRatio": 0.4, "audienceWatchRatio": 0.8},
                                         {"elapsedVideoTimeRatio": 0.3, "audienceWatchRatio": 1.2}]}
        self.captions = {"accountId": "a", "videoId": "v", "cues": [
            {"start": 28, "end": 31, "text": "demo"},
            {"start": 29, "end": 32, "text": "demo continues"},
            {"start": 40, "end": 43, "text": "next"},
        ]}

    def test_overlaps_and_rewatches(self):
        interval, = align_retention(self.curve, self.captions)["drops"]
        self.assertEqual(interval["dropPercentagePoints"], 40)
        self.assertEqual((interval["fromSeconds"], interval["toSeconds"]), (30, 40))
        self.assertEqual(interval["cues"], ["demo", "demo continues"])

    def test_uncertain_positions_and_missing_samples(self):
        self.curve["durationSeconds"] = None
        self.assertNotIn("fromSeconds", align_retention(self.curve)["drops"][0])
        self.curve["retentionCurve"].append({"elapsedVideoTimeRatio": 0.35})
        self.assertEqual(align_retention(self.curve)["drops"], [])
        self.curve["retentionCurve"] = []
        self.curve["note"] = "Processing"
        self.assertEqual(align_retention(self.curve)["note"], "Processing")

    def test_rises_are_reported_separately_from_drops(self):
        self.curve["retentionCurve"][0]["audienceWatchRatio"] = 1.4
        result = align_retention(self.curve)
        self.assertFalse(result["drops"])
        self.assertEqual(result["rises"][0]["risePercentagePoints"], 20)

    def test_identity_mismatch(self):
        for key in ("accountId", "videoId"):
            with self.subTest(key=key), self.assertRaises(ValueError):
                align_retention(self.curve, {**self.captions, key: "other"})

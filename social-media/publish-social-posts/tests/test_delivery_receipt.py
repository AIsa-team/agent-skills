import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from delivery_receipt import delivery_receipt


class ReceiptTests(unittest.TestCase):
    def test_same_platform_two_accounts_and_unreported_target(self):
        approved = {"platforms": [{"accountId": a, "platform": "linkedin"} for a in ("a", "b", "c")]}
        response = {"id": "p", "status": "partial", "platforms": [
            {"accountId": "b", "status": "failed", "error": {"retryHint": "reconcile_first", "retryable": True}},
            {"accountId": "a", "status": "published", "platformPostId": "native"},
            {"accountId": "other", "status": "scheduled"},
        ]}
        rows = delivery_receipt(approved, response)["destinations"]
        self.assertEqual([r["status"] for r in rows], ["published", "failed", "unconfirmed", "scheduled"])
        self.assertEqual(rows[0]["platformPostId"], "native")
        self.assertEqual(rows[1]["retryHint"], "reconcile_first")
        self.assertFalse(rows[3]["requested"])

    def test_accepted_response_has_no_confirmed_destinations(self):
        approved = {"platforms": [{"accountId": "a", "scheduledFor": "2026-12-01T12:00:00Z"}]}
        for platforms in (None, []):
            receipt = delivery_receipt(approved, {"id": "p", "status": "publishing", "platforms": platforms})
            row, = receipt["destinations"]
            self.assertEqual(row["status"], "unconfirmed")
            self.assertEqual(row["scheduledFor"], approved["platforms"][0]["scheduledFor"])

    def test_rejects_known_unrelated_post(self):
        with self.assertRaises(ValueError):
            delivery_receipt({"id": "p", "platforms": [{"accountId": "a"}]}, {"id": "x", "status": "published"})

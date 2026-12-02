"""Match a post response to the approved destinations. This helper only reads local files."""

import argparse
import json
from pathlib import Path


def targets_by_account(payload):
    if not isinstance(payload, dict) or not isinstance(payload.get("platforms"), list):
        raise ValueError("Expected a post data object with a platforms list")
    targets = {}
    for item in payload["platforms"]:
        account = item.get("accountId") if isinstance(item, dict) else None
        if not isinstance(account, str) or not account or account in targets:
            raise ValueError("Each destination must have a distinct nonempty accountId")
        targets[account] = item
    return targets


def delivery_receipt(approved, observed):
    expected = targets_by_account(approved)
    if not expected:
        raise ValueError("The approved request has no destinations")
    if not isinstance(observed, dict) or "status" not in observed or not observed.get("id"):
        raise ValueError("Expected a post response with an id and status")
    if approved.get("id") and approved["id"] != observed["id"]:
        raise ValueError("Response belongs to a different post")
    if approved.get("profileId") and observed.get("profileId") and approved["profileId"] != observed["profileId"]:
        raise ValueError("Response belongs to a different profile")
    # An async response may omit platforms or return null. Its overall status
    # cannot establish the delivery state of any individual destination.
    delivered = targets_by_account({"platforms": [] if observed.get("platforms") is None else observed["platforms"]})
    rows = []
    for account in dict.fromkeys([*expected, *delivered]):
        target = expected.get(account, {})
        result = delivered.get(account, {})
        error = result.get("error") or {}
        if not isinstance(error, dict):
            raise ValueError("Expected structured platform error information")
        rows.append({
            "accountId": account,
            "platform": result.get("platform") or target.get("platform"),
            "requested": account in expected,
            "status": result.get("status") or "unconfirmed",
            "scheduledFor": result.get("scheduledFor") or target.get("scheduledFor") or approved.get("scheduledFor"),
            "platformPostId": result.get("platformPostId"),
            "platformPostUrl": result.get("platformPostUrl"),
            "errorCategory": error.get("category"),
            "retryHint": error.get("retryHint"),
        })
    return {"postId": observed["id"], "postStatus": observed.get("status"),
            "timezone": observed.get("timezone") or approved.get("timezone"), "destinations": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("approved", type=Path, help="Original approved post body")
    parser.add_argument("observed", type=Path, help="Latest post response data")
    args = parser.parse_args()
    try:
        receipt = delivery_receipt(json.loads(args.approved.read_text(encoding="utf-8")),
                                   json.loads(args.observed.read_text(encoding="utf-8")))
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(receipt, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

"""Build a minimal CI failure packet from synthetic structured records."""
import json
from pathlib import Path

ALLOWED_ERRORS = {"timeout", "assertion_failed"}


def evidence_packet(records):
    return [
        {"test_id": "orders-health", "error_code": record["error_code"]}
        for record in records
        if record.get("test_id") == "orders-health"
        and record.get("status") == "failed"
        and record.get("error_code") in ALLOWED_ERRORS
    ]


if __name__ == "__main__":
    fixture = Path(__file__).with_name("ci-events.json")
    print(json.dumps(evidence_packet(json.loads(fixture.read_text(encoding="utf-8")))))

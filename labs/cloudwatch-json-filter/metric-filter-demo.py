"""Demonstrate exact matching on one top-level field in synthetic JSON logs."""
import argparse
import json

EVENTS = (
    '{"level":"INFO","message":"request started"}',
    '{"level":"ERROR","message":"payment timed out"}',
    '{"level":"error","message":"lowercase control"}',
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--field", required=True, choices=["severity", "level"])
    args = parser.parse_args()
    matches = [
        event
        for line in EVENTS
        if (event := json.loads(line)).get(args.field) == "ERROR"
    ]
    for event in matches:
        print(event["message"])
    print(f"{len(matches)}/{len(EVENTS)} events matched")


if __name__ == "__main__":
    main()

import argparse
from collections import Counter
import json
from pathlib import Path


def p95(counts):
    total = sum(counts.values())
    if total == 0:
        raise ValueError("p95 requires at least one request")
    rank = (95 * total + 99) // 100
    cumulative = 0
    for latency, count in sorted(counts.items()):
        cumulative += count
        if cumulative >= rank:
            return latency


def review(evidence, claimed_ms):
    combined = Counter()
    for observations in evidence["regions"].values():
        for observation in observations:
            combined[observation["latency_ms"]] += observation["count"]
    actual_ms = p95(combined)
    print(f"Combined p95: {actual_ms} ms across {sum(combined.values())} requests")
    if claimed_ms != actual_ms:
        print(f"HOLD: claimed p95 was {claimed_ms} ms")
        return 1
    print("MATCH: claimed p95 agrees with the fixture")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("claimed_ms", type=int)
    args = parser.parse_args()
    evidence = json.loads(Path(__file__).with_name("evidence.json").read_text())
    raise SystemExit(review(evidence, args.claimed_ms))

#!/usr/bin/env python3
"""Demonstrate and repair a startup failure caused by an invalid worker count."""
import argparse
import os


def worker_count():
    raw_count = os.environ.get("WORKER_COUNT", "")
    try:
        count = int(raw_count)
    except ValueError:
        raise ValueError(f"WORKER_COUNT must be an integer; received {raw_count!r}") from None
    if count < 1:
        raise ValueError("WORKER_COUNT must be at least 1")
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    try:
        count = worker_count()
    except ValueError as error:
        parser.exit(2, f"Startup configuration error: {error}\n")
    print(f"Startup configuration valid: {count} workers")


if __name__ == "__main__":
    main()

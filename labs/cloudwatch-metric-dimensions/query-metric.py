"""Look up a synthetic CloudWatch metric by its exact dimension set."""
import argparse

SERIES = {frozenset({("Service", "orders"), ("Environment", "staging")}): (42, 48, 51)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--service", required=True)
    parser.add_argument("--environment")
    args = parser.parse_args()
    dimensions = {("Service", args.service)}
    if args.environment is not None:
        dimensions.add(("Environment", args.environment))
    values = SERIES.get(frozenset(dimensions), ())
    print(f"SIMULATED OrdersProcessed datapoints: {list(values)}")
    return 0 if values else 1


if __name__ == "__main__":
    raise SystemExit(main())

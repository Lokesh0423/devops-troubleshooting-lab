"""Simulate an EC2 lookup in two synthetic regional inventories."""
import argparse

INSTANCE_ID = "i-0123456789abcdef0"
INVENTORY = {"eu-central-1": {INSTANCE_ID}, "eu-west-1": set()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--region", choices=INVENTORY, required=True)
    parser.add_argument("--instance-id", default=INSTANCE_ID)
    args = parser.parse_args()
    if args.instance_id not in INVENTORY[args.region]:
        print(f"SIMULATED InvalidInstanceID.NotFound in {args.region}")
        return 1
    print(f"SIMULATED found {args.instance_id} in {args.region}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

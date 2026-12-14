"""Check an ECS task image reference against a synthetic ECR inventory."""
import argparse

REPOSITORY = "000000000000.dkr.ecr.eu-central-1.amazonaws.com/orders"
PUBLISHED_TAGS = {"build-104"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", required=True, help="Image tag in the task definition")
    args = parser.parse_args()
    image = f"{REPOSITORY}:{args.tag}"
    if args.tag not in PUBLISHED_TAGS:
        print(f"SIMULATED image tag missing: {image}")
        return 1
    print(f"SIMULATED image tag exists: {image}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

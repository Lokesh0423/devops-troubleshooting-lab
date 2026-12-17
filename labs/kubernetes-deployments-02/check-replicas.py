"""Validate the replicas field in these Deployment YAML fixtures."""
import argparse
from pathlib import Path

import yaml


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    with args.manifest.open(encoding="utf-8") as file:
        replicas = yaml.safe_load(file)["spec"]["replicas"]
    if type(replicas) is not int or not 0 <= replicas <= 2147483647:
        print(f"Invalid spec.replicas: {replicas!r} ({type(replicas).__name__})")
        return 1
    print(f"Valid spec.replicas: {replicas} (int)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

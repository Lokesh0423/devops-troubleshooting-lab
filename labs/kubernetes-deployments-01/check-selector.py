"""Check a Deployment's matchLabels against its Pod template."""
import argparse
from pathlib import Path

import yaml


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    deployment = yaml.safe_load(args.manifest.read_text())
    spec = deployment["spec"]
    selector = spec["selector"]["matchLabels"]
    labels = spec["template"]["metadata"]["labels"]
    mismatches = [f"{key}={value}" for key, value in selector.items() if labels.get(key) != value]
    if mismatches:
        print("Selector mismatch: Pod template must supply " + ", ".join(mismatches))
        return 1
    print(f"Selector matches Pod template. Desired replicas: {spec['replicas']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

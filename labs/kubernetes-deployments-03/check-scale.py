"""Check that these two Deployment fixtures differ only in replica count."""
import argparse
from pathlib import Path

import yaml


def check_scale(before, after):
    for manifest in (before, after):
        if manifest.get("apiVersion") != "apps/v1" or manifest.get("kind") != "Deployment":
            raise ValueError("Expected an apps/v1 Deployment")
        replicas = manifest["spec"]["replicas"]
        if type(replicas) is not int or replicas < 0:
            raise ValueError("Replica count must be a non-negative integer")
        selector = manifest["spec"]["selector"]["matchLabels"]
        labels = manifest["spec"]["template"]["metadata"]["labels"]
        if not selector or any(labels.get(key) != value for key, value in selector.items()):
            raise ValueError("Selector must match the Pod template labels")
    if before["spec"]["replicas"] == after["spec"]["replicas"]:
        raise ValueError("Replica counts must differ")
    import copy
    normalized_before, normalized_after = copy.deepcopy(before), copy.deepcopy(after)
    del normalized_before["spec"]["replicas"]
    del normalized_after["spec"]["replicas"]
    if normalized_before != normalized_after:
        raise ValueError("Fields other than spec.replicas changed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        before = yaml.safe_load(args.before.read_text(encoding="utf-8"))
        after = yaml.safe_load(args.after.read_text(encoding="utf-8"))
        check_scale(before, after)
    except (ValueError, KeyError, TypeError, OSError, yaml.YAMLError) as error:
        print(f"Invalid scale fixtures: {error}")
        return 1
    print(f"Replica count: {before['spec']['replicas']} -> {after['spec']['replicas']}")
    print("Selector and Pod template unchanged")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

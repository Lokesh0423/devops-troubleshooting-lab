import copy
import os
from pathlib import Path
import resource
import subprocess
import sys

import yaml


def read_manifest(name):
    return yaml.safe_load(Path(__file__).with_name(name).read_text())


def worker(manifest):
    return manifest["spec"]["template"]["spec"]["containers"][0]


def run_worker(container):
    memory = container["resources"]["limits"]["memory"]
    assert memory.endswith("Mi"), f"unexpected memory unit: {memory}"
    limit = int(memory[:-2]) * 1024**2
    env = {**os.environ, "LAB_ONCE": "1"}
    env.update((entry["name"], entry["value"]) for entry in container["env"])
    _, *args = container["command"]

    def cap_address_space():
        resource.setrlimit(resource.RLIMIT_AS, (limit, limit))

    return subprocess.run(
        [sys.executable, *args], env=env, preexec_fn=cap_address_space,
        text=True, capture_output=True, timeout=10,
    )


if __name__ == "__main__":
    bad = read_manifest("bad.yaml")
    good = read_manifest("good.yaml")
    expected = copy.deepcopy(bad)
    worker(expected)["resources"]["limits"]["memory"] = "96Mi"
    assert good == expected, "the only change should be the container memory limit"

    failed = run_worker(worker(bad))
    assert failed.returncode == 1 and "MemoryError" in failed.stderr, failed
    print("32 MiB address-space cap: MemoryError (exit 1)")

    recovered = run_worker(worker(good))
    assert recovered.returncode == 0, recovered
    assert recovered.stdout.strip() == "allocated and touched 48 MiB", recovered
    print("96 MiB address-space cap: allocated and touched 48 MiB (exit 0)")

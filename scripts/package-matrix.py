#!/usr/bin/env python3

import argparse
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def discover_packages() -> list[dict[str, str]]:
    packages = []
    for directory in sorted(path for path in ROOT.iterdir() if path.is_dir()):
        if directory.name.startswith("."):
            continue
        spec_files = sorted(directory.glob("*.spec"))
        if len(spec_files) != 1:
            continue
        spec = spec_files[0]
        packages.append(
            {
                "name": directory.name,
                "directory": directory.name,
                "spec": spec.relative_to(ROOT).as_posix(),
                "spec_name": spec.name,
                "build_method": "mock_scm",
            }
        )
    return packages


def check_packages(packages: list[dict[str, str]]) -> None:
    if not packages:
        raise SystemExit("no package directories discovered")
    names = [package["name"] for package in packages]
    if len(names) != len(set(names)):
        raise SystemExit("duplicate package names detected")
    for directory in sorted(path for path in ROOT.iterdir() if path.is_dir()):
        if directory.name.startswith("."):
            continue
        spec_files = sorted(directory.glob("*.spec"))
        if len(spec_files) > 1:
            listed = ", ".join(spec.name for spec in spec_files)
            raise SystemExit(f"{directory.name}: expected one spec file, found: {listed}")
    for package in packages:
        spec = ROOT / package["spec"]
        if not spec.is_file():
            raise SystemExit(f"missing spec: {package['spec']}")
        result = subprocess.run(
            ["rpmspec", "-P", str(spec)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            text=True,
        )
        if result.returncode != 0:
            raise SystemExit(
                f"spec parse failed: {package['spec']}: {result.stderr.strip()}"
            )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    packages = discover_packages()
    if args.check:
        check_packages(packages)
        print(f"Validated {len(packages)} package specs")
        return 0

    print(json.dumps(packages, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())

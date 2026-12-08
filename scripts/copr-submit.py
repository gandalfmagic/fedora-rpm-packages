#!/usr/bin/env python3

import argparse
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run(args: list[str]) -> None:
    subprocess.run(args, check=True)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", default="gandalfmagic/fedora-rpm-packages")
    parser.add_argument("--clone-url")
    parser.add_argument("--branch")
    parser.add_argument("--spec")
    parser.add_argument("--package")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--nowait", action="store_true")
    parser.add_argument(
        "--check-pushed",
        action="store_true",
        help="require the branch tip on origin to match the local HEAD",
    )
    parser.add_argument(
        "--enable-net",
        choices=("on", "off"),
        default="on",
        help="allow buildroot network access (needed for Maven/Cargo dependencies)",
    )
    args = parser.parse_args()

    if not args.package and not args.all:
        parser.error("one of --package or --all is required")
    if args.package and args.all:
        parser.error("--package and --all cannot be used together")

    clone_url = args.clone_url
    if not clone_url:
        clone_url = subprocess.run(
            ["git", "-C", str(ROOT), "remote", "get-url", "origin"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()

    if clone_url.startswith("git@github.com:"):
        clone_url = "https://github.com/" + clone_url.removeprefix("git@github.com:")

    branch = args.branch
    if not branch:
        branch = subprocess.run(
            ["git", "-C", str(ROOT), "branch", "--show-current"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip() or "main"

    matrix = subprocess.run(
        [sys.executable, str(ROOT / "scripts/package-matrix.py"), "--format", "json"],
        check=True,
        capture_output=True,
        text=True,
    )
    packages = json.loads(matrix.stdout)
    if args.all:
        selected = packages
    else:
        selected = [package for package in packages if package["name"] == args.package]
        if not selected:
            parser.error(f"unknown package: {args.package}")

    if args.check_pushed:
        local_head = subprocess.run(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
        remote = subprocess.run(
            ["git", "-C", str(ROOT), "ls-remote", "origin", f"refs/heads/{branch}"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.split()
        remote_head = remote[0] if remote else ""
        if remote_head != local_head:
            parser.error(
                f"{branch} is not pushed at local HEAD {local_head}; "
                f"push it before submitting to COPR"
            )

    for package in selected:
        subdir = package["directory"]
        spec = args.spec if args.spec and len(selected) == 1 else Path(package["spec"]).name
        run(
            [
                "copr-cli",
                "buildscm",
                args.project,
                "--clone-url",
                clone_url,
                "--commit",
                branch,
                "--subdir",
                subdir,
                "--spec",
                spec,
                "--enable-net",
                args.enable_net,
            ] + (["--nowait"] if args.nowait else [])
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())

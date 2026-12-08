#!/usr/bin/env python3

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def git_output(*args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(ROOT), *args],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", default="gandalfmagic/fedora-rpm-packages")
    parser.add_argument("--package")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--branch")
    parser.add_argument("--spec")
    parser.add_argument("--nowait", action="store_true")
    parser.add_argument("--check-pushed", action="store_true")
    args = parser.parse_args()

    if bool(args.package) == bool(args.all):
        parser.error("provide exactly one of --package or --all")

    packages = json.loads(subprocess.run(
        [sys.executable, str(ROOT / "scripts/package-matrix.py")],
        check=True,
        capture_output=True,
        text=True,
    ).stdout)

    if args.all:
        selected = packages
    else:
        selected = [package for package in packages if package["name"] == args.package]
        if not selected:
            parser.error(f"unknown package: {args.package}")

    branch = args.branch or git_output("branch", "--show-current") or "main"

    if args.check_pushed:
        local_head = git_output("rev-parse", "HEAD")
        remote_head = subprocess.run(
            ["git", "-C", str(ROOT), "ls-remote", "origin", f"refs/heads/{branch}"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.split()
        if not remote_head or remote_head[0] != local_head:
            parser.error(f"{branch} is not pushed at local HEAD {local_head}")

    clone_url = git_output("remote", "get-url", "origin")
    if clone_url.startswith("git@github.com:"):
        clone_url = "https://github.com/" + clone_url.removeprefix("git@github.com:")

    for package in selected:
        spec = Path(args.spec).name if args.spec and len(selected) == 1 else package["spec_name"]
        run = [
            "copr-cli",
            "buildscm",
            args.project,
            "--clone-url",
            clone_url,
            "--commit",
            branch,
            "--subdir",
            package["directory"],
            "--spec",
            spec,
            "--enable-net",
            "on",
        ]
        if args.nowait:
            run.append("--nowait")
        subprocess.run(run, check=True)

    return 0


if __name__ == "__main__":
    sys.exit(main())

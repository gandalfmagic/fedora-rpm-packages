#!/usr/bin/env python3

import argparse
import subprocess
import sys


def run(args: list[str]) -> None:
    subprocess.run(args, check=True)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", required=True)
    parser.add_argument("--clone-url", required=True)
    parser.add_argument("--branch", default="main")
    parser.add_argument("--spec", required=True)
    parser.add_argument("--package", required=True)
    parser.add_argument("--nowait", action="store_true")
    args = parser.parse_args()

    run(
        [
            "copr-cli",
            "buildmock",
            args.project,
            "--scm-type",
            "git",
            "--scm-url",
            args.clone_url,
            "--scm-branch",
            args.branch,
            "--spec",
            args.spec,
        ] + (["--nowait"] if args.nowait else [])
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

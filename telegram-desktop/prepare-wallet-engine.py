#!/usr/bin/python3

import pathlib
import re
import shutil
import subprocess
import sys


def main() -> int:
    if len(sys.argv) != 4:
        print(
            "Usage: prepare-wallet-engine.py <third-party-dir> "
            "<prepare.py> <wallet-engine.patch>",
            file=sys.stderr,
        )
        return 2

    root = pathlib.Path(sys.argv[1]).resolve()
    prepare_script = pathlib.Path(sys.argv[2]).resolve()
    wallet_patch = pathlib.Path(sys.argv[3]).resolve()

    prepare_text = prepare_script.read_text()
    revision_match = re.search(
        r"walletEngineRevision\s*=\s*['\"]([0-9a-f]+)['\"]",
        prepare_text,
    )
    if not revision_match:
        raise RuntimeError("Cannot determine pinned wallet-engine revision")

    checkout = root / "wallet-engine"
    shutil.rmtree(checkout, ignore_errors=True)
    subprocess.run(["git", "init", "wallet-engine"], cwd=root, check=True)
    subprocess.run(
        ["git", "remote", "add", "origin", "https://github.com/i582/wallet-engine.git"],
        cwd=checkout,
        check=True,
    )
    subprocess.run(
        ["git", "fetch", "--depth=1", "origin", revision_match.group(1)],
        cwd=checkout,
        check=True,
    )
    subprocess.run(["git", "checkout", "FETCH_HEAD"], cwd=checkout, check=True)
    subprocess.run(["git", "apply", str(wallet_patch)], cwd=checkout, check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

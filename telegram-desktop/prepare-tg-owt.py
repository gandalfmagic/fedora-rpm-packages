#!/usr/bin/python3

import pathlib
import re
import shutil
import subprocess
import sys
import os


def main() -> int:
    if len(sys.argv) != 5:
        print(
            "Usage: prepare-tg-owt.py <prepare.py> <source-dir> <prefix-dir> <vp9-patch>",
            file=sys.stderr,
        )
        return 2

    prepare_script = pathlib.Path(sys.argv[1]).resolve()
    source_dir = pathlib.Path(sys.argv[2]).resolve()
    prefix_dir = pathlib.Path(sys.argv[3]).resolve()
    vp9_patch = pathlib.Path(sys.argv[4]).resolve()
    build_dir = source_dir.parent / "tg-owt-build"

    prepare_text = prepare_script.read_text()
    stage_match = re.search(
        r"stage\(['\"]tg_owt['\"],\s*\"\"\"(.*?)\"\"\"\)",
        prepare_text,
        re.DOTALL,
    )
    if not stage_match:
        raise RuntimeError("Cannot find tg_owt stage in prepare.py")

    revision_match = re.search(
        r"git checkout ([0-9a-f]+)",
        stage_match.group(1),
    )
    if not revision_match:
        raise RuntimeError("Cannot determine pinned tg_owt revision")

    shutil.rmtree(source_dir, ignore_errors=True)
    shutil.rmtree(build_dir, ignore_errors=True)
    shutil.rmtree(prefix_dir, ignore_errors=True)

    subprocess.run(
        ["git", "clone", "https://github.com/desktop-app/tg_owt.git", str(source_dir)],
        check=True,
    )
    subprocess.run(
        ["git", "fetch", "--depth=1", "origin", revision_match.group(1)],
        cwd=source_dir,
        check=True,
    )
    subprocess.run(["git", "checkout", "FETCH_HEAD"], cwd=source_dir, check=True)
    subprocess.run(
        ["git", "submodule", "update", "--init", "--recursive"],
        cwd=source_dir,
        check=True,
    )

    subprocess.run(
        ["git", "apply", "--check", str(vp9_patch)],
        cwd=source_dir,
        check=True,
    )
    subprocess.run(
        ["git", "apply", str(vp9_patch)],
        cwd=source_dir,
        check=True,
    )

    build_dir.mkdir(parents=True)
    subprocess.run(
        [
            "cmake",
            "-S",
            str(source_dir),
            "-B",
            str(build_dir),
            "-G",
            "Ninja",
            "-DCMAKE_BUILD_TYPE=Release",
            "-DCMAKE_INSTALL_PREFIX=" + str(prefix_dir),
            "-DCMAKE_POSITION_INDEPENDENT_CODE=ON",
            "-DTG_OWT_PACKAGED_BUILD=ON",
            "-DTG_OWT_USE_X11=ON",
            "-DTG_OWT_USE_PIPEWIRE=ON",
            "-DTG_OWT_BUILD_AUDIO_BACKENDS=OFF",
        ],
        check=True,
    )
    build_jobs = os.environ.get("RPM_BUILD_NCPUS", "").strip()
    build_command = ["cmake", "--build", str(build_dir)]
    if build_jobs:
        build_command.extend(["--parallel", build_jobs])
    else:
        build_command.append("--parallel")
    subprocess.run(build_command, check=True)
    subprocess.run(
        ["cmake", "--install", str(build_dir)],
        check=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

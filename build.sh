#!/bin/bash

# Retrieve the path to this script and its directory
SCRIPT_PATH=$(realpath "$0")
SCRIPT_DIR=$(dirname "$SCRIPT_PATH")

# Build Joplin RPMs using the build-rpm.sh script
cd "$SCRIPT_DIR/joplin" || exit 1
build-rpm.sh . --vars isTestBuild=0,isPreReleaseVersion=0

# Returnto the script main directory at the end of the script
cd "$SCRIPT_DIR" || exit 1

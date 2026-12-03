#!/bin/sh
# The OLD way (a static nginx stack); it goes away when the designer runs as a base app (docs/DEPLOY.md).
# Builds the site and copies it into a checkout of the stack repository: scripts/deploy.sh <stack-repo-path>
# Then commit and push there, and sync the stack "ui-designer" in the container manager.
set -e
[ -n "$1" ] || { echo "usage: scripts/deploy.sh <stack-repo-path>"; exit 2; }
python3 -I "$(dirname "$0")/../designer/src/build.py"
rm -rf "$1/ui-designer/site" && cp -r "$(dirname "$0")/../designer/site" "$1/ui-designer/site"
echo "copied to $1/ui-designer/site"

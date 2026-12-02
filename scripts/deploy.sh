#!/bin/sh
# Builds the site and copies it into a checkout of the stack repository: scripts/deploy.sh <stack-repo-path>
# Then commit and push there, and sync the stack "ui-designer" in the container manager.
set -e
[ -n "$1" ] || { echo "usage: scripts/deploy.sh <stack-repo-path>"; exit 2; }
python3 -I src/build.py
rm -rf "$1/ui-designer/site" && cp -r site "$1/ui-designer/site"
echo "copied to $1/ui-designer/site"

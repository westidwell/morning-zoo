#!/bin/sh
# Builds dist/morning-zoo.plugin: the one file people upload in Claude under Customize > Plugins > Add > Upload plugin.
# Run from the repository root:  sh tools/package.sh
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p "$ROOT/dist"
rm -f "$ROOT/dist/morning-zoo.plugin"
cd "$ROOT/plugins/morning-zoo"
cp "$ROOT/LICENSE" ./LICENSE
zip -q -r -X "$ROOT/dist/morning-zoo.plugin" . -x "*.DS_Store" -x "__pycache__/*" -x "*/__pycache__/*"
echo "built dist/morning-zoo.plugin ($(wc -c < "$ROOT/dist/morning-zoo.plugin") bytes)"

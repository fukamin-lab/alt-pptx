#!/usr/bin/env bash
# Stage the Alt-Pptx Nightly-only handoff for the Arch packager.
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
source_tree="$1"
work="$2"
destination="$3"
basename="$4"
stage="$work/$basename"

mkdir -p "$work"
cp -R "$source_tree" "$stage"
mkdir "$stage/bin/.alt-pptx-nightly"
mv "$stage/bin/alt-pptx" "$stage/bin/.alt-pptx-nightly/alt-pptx-bin"
cp "$here/nightly-package-launch.sh" "$stage/bin/alt-pptx"
chmod 755 "$stage/bin/alt-pptx"
tar -C "$work" -czf "$destination/$basename.tar.gz" "$basename"
echo "wrote $destination/$basename.tar.gz"

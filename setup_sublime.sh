#!/usr/bin/env bash
set -euo pipefail

REPO_URL="https://github.com/khan-debug/CodeEditorSetups.git"
SUBPATH="sublime-text/Packages"
TARGET="/home/aarijkhan/.config/sublime-text/Packages"
TMP_DIR="$(mktemp -d)"

cleanup() {
  rm -rf "$TMP_DIR"
}
trap cleanup EXIT

git clone --depth=1 --filter=blob:none --sparse "$REPO_URL" "$TMP_DIR/repo"
git -C "$TMP_DIR/repo" sparse-checkout set "$SUBPATH"

SRC="$TMP_DIR/repo/$SUBPATH"
[ -d "$SRC" ] || { echo "Missing $SUBPATH in repo"; exit 1; }

mkdir -p "$(dirname "$TARGET")"
if [ -L "$TARGET" ]; then
  rm -f "$TARGET"
elif [ -d "$TARGET" ]; then
  mv "$TARGET" "${TARGET}.bak.$(date +%s)"
fi

mkdir -p "$TARGET"
cp -a "$SRC/." "$TARGET/"

if [ -L "$TARGET" ]; then
  ln -sfn "$TARGET" "$TARGET"
fi
#!/usr/bin/env bash
set -euo pipefail

REPO_URL="https://github.com/khan-debug/CodeEditorSetups.git"
SUBPATH="sublime-text/Packages"

CONFIG_DIR="$HOME/.config/sublime-text"
TARGET="$CONFIG_DIR/Packages"

TMP_DIR="$(mktemp -d)"
REPO_DIR="$TMP_DIR/repo"

cleanup() {
    rm -rf "$TMP_DIR"
}
trap cleanup EXIT

echo "==> Cloning repository..."
git clone "$REPO_URL" "$REPO_DIR"

echo "==> Running Python script..."
if [ -f "$REPO_DIR/sublimePatcher.py" ]; then
    python3 "$REPO_DIR/sublimePatcher.py"
else
    echo "Warning: sublimePatcher.py not found. Skipping."
fi

SRC="$REPO_DIR/$SUBPATH"

if [ ! -d "$SRC" ]; then
    echo "Error: Missing $SUBPATH"
    exit 1
fi

echo "==> Creating Sublime Text config directory..."
mkdir -p "$CONFIG_DIR"

if [ -d "$TARGET" ] || [ -L "$TARGET" ]; then
    mv "$TARGET" "${TARGET}.bak.$(date +%s)"
fi

echo "==> Copying Packages..."
mkdir -p "$TARGET"
cp -a "$SRC/." "$TARGET/"

echo "==> Setup completed successfully!"
echo "Packages installed at: $TARGET"

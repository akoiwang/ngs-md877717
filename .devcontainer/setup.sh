#!/usr/bin/env bash
# Runs once when a codespace is created. Puts a working copy of the course
# data at /home/manager/course_data, the path used in the exercises.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="$HOME/course_data"

if [ ! -d "$DEST" ]; then
  echo "Copying course data to $DEST ..."
  cp -r "$REPO/course_data" "$DEST"
fi

if ! grep -q "NGS course" "$HOME/.bashrc" 2>/dev/null; then
  cat >> "$HOME/.bashrc" <<'EOF'

# NGS course welcome message
echo "NGS course | data: ~/course_data | instructions: the page on the left"
EOF
fi

echo "Setup finished. Course data is in $DEST"

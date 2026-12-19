#!/usr/bin/env bash
# Puts a working copy of the course data at /home/manager/course_data, the
# path used in the exercises. Runs when a codespace is created and every time
# it starts (after .devcontainer/update.sh), and can be run by hand:
#   bash /workspaces/ngs-md877717/.devcontainer/setup.sh
# It only copies module folders that are missing, so students' own files in
# modules they have already started are never touched.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="$HOME/course_data"
mkdir -p "$DEST"

for src in "$REPO"/course_data/*; do
  name="$(basename "$src")"
  if [ ! -e "$DEST/$name" ]; then
    echo "Copying course data: $name ..."
    cp -r "$src" "$DEST/$name"
  fi
done

if ! grep -q "NGS course" "$HOME/.bashrc" 2>/dev/null; then
  cat >> "$HOME/.bashrc" <<'EOF'

# NGS course welcome message
echo "NGS course | data: ~/course_data | instructions: the page on the left"
EOF
fi

echo "Setup finished. Course data is in $DEST"

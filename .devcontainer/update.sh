#!/usr/bin/env bash
# Runs every time a codespace starts. Fetches new exercise pages and data from
# GitHub, then copies any new module data to ~/course_data (setup.sh).
# Never fails the start-up: if the update cannot be done, the codespace still
# opens with what it already has.
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if git -C "$REPO" pull --ff-only --quiet 2>/dev/null; then
  echo "Course material is up to date."
else
  echo "Could not update the course material from GitHub (continuing with the current copy)."
fi

bash "$REPO/.devcontainer/setup.sh" || true

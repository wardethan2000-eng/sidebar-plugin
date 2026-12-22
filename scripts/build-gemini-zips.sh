#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SKILLS_DIR="$ROOT/gemini/skills"
DIST_DIR="$ROOT/gemini/dist"

mkdir -p "$DIST_DIR"
rm -f "$DIST_DIR"/*.zip

for dir in "$SKILLS_DIR"/*/; do
  name="$(basename "$dir")"
  (cd "$dir" && zip -q -r "$DIST_DIR/$name.zip" .)
  echo "Built gemini/dist/$name.zip"
done

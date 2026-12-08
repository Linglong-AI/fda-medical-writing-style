#!/usr/bin/env bash
set -euo pipefail

# Sync this fda-medical-writing-style directory to one or more target skill directories.
# Defaults to --dry-run (preview only). Pass --apply to perform actual sync.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"

APPLY=0
TARGETS=()

usage() {
  cat <<EOF
Usage:
  bash scripts/sync_skills.sh [--apply] <target_dir_1> [target_dir_2 ...]

Notes:
  - Runs in --dry-run mode by default (preview only).
  - Pass --apply to write changes to target directories.
  - Safety guard: each target directory basename must be fda-medical-writing-style.

Examples:
  bash scripts/sync_skills.sh ~/.codex/skills/fda-medical-writing-style
  bash scripts/sync_skills.sh --apply ~/.codex/skills/fda-medical-writing-style ~/.copilot/skills/fda-medical-writing-style
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --apply)
      APPLY=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      TARGETS+=("$1")
      shift
      ;;
  esac
done

if [[ ${#TARGETS[@]} -eq 0 ]]; then
  usage
  exit 1
fi

for raw_target in "${TARGETS[@]}"; do
  target="${raw_target%/}"
  base="$(basename "$target")"
  if [[ "$base" != "fda-medical-writing-style" ]]; then
    echo "Error: target directory basename must be fda-medical-writing-style (got: $target)" >&2
    exit 2
  fi

  src_real="$(cd "$SOURCE_DIR" && pwd -P)"
  if [[ -d "$target" ]]; then
    dst_real="$(cd "$target" && pwd -P)"
    if [[ "$src_real" == "$dst_real" ]]; then
      echo "Skipping source directory itself: $target"
      continue
    fi
  fi

  RSYNC_FLAGS=(-av --delete --exclude='.git' --exclude='.DS_Store' --exclude='__pycache__' --exclude='*.pyc')
  if [[ $APPLY -eq 0 ]]; then
    RSYNC_FLAGS+=(--dry-run --itemize-changes)
    echo "=== [DRY-RUN] Preview: ${SOURCE_DIR} -> ${target} ==="
  else
    mkdir -p "$target"
    echo "=== [APPLY] Syncing: ${SOURCE_DIR} -> ${target} ==="
  fi

  rsync "${RSYNC_FLAGS[@]}" "${SOURCE_DIR}/" "${target}/"
done

if [[ $APPLY -eq 0 ]]; then
  echo ""
  echo "Dry-run complete; no files were modified. Re-run with --apply to sync."
fi

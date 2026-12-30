#!/usr/bin/env bash
# Verify the Phase C revision freeze (e6d86230...). The frozen script rev_freeze.py looks for the post-study
# freeze at ~/ANCHOR_v2.2/ps_code/PS_FREEZE.json (the original server path); this wrapper points it at the copy
# in this repository through a temporary HOME, without modifying the frozen script.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMPH="$(mktemp -d)"
mkdir -p "$TMPH/ANCHOR_v2.2/ps_code"
cp "$ROOT/PS_FREEZE.json" "$TMPH/ANCHOR_v2.2/ps_code/"
HOME="$TMPH" "${PYTHON:-python3}" -I "$ROOT/scripts/revision/rev_freeze.py" verify
rm -rf "$TMPH"

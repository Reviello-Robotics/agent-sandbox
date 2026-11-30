#!/usr/bin/env bash
set -euo pipefail
python3 -m venv .venv
. .venv/bin/activate
pip install -q -e '.[dev]'
echo "setup complete for $LINEAR_ISSUE_IDENTIFIER"

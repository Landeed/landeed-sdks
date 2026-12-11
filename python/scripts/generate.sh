#!/usr/bin/env bash
# Regenerates src/landeed from openapi.json and VERSION, which the root scripts/generate.sh
# copies here first. Run that one: scripts/generate.sh python
set -euo pipefail
cd "$(dirname "$0")/.."

mkdir -p src
log=$(mktemp)
uvx --python 3.13 --from openapi-python-client==0.28.0 openapi-python-client generate \
  --path openapi.json \
  --config openapi-python-client.yaml \
  --meta none \
  --output-path src/landeed \
  --overwrite 2>&1 | tee "$log"

if grep -qE "Unable to|will not be generated|will be omitted|duplicate models|Warning" "$log"; then
  echo "The generator skipped part of the schema; see the warnings above." >&2
  exit 1
fi

python3 - <<'PY'
import re
from pathlib import Path

semver = Path("VERSION").read_text().strip()
pep440 = re.sub(r"-(alpha|beta|rc)\.(\d+)$", lambda m: {"alpha": "a", "beta": "b", "rc": "rc"}[m[1]] + m[2], semver)
pyproject = Path("pyproject.toml")
pyproject.write_text(re.sub(r'^version = "[^"]*"$', f'version = "{pep440}"', pyproject.read_text(), count=1, flags=re.M))
PY

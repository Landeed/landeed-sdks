#!/usr/bin/env bash
# Regenerates src/ from openapi.json and VERSION, which the root scripts/generate.sh
# copies here first. Run that one: scripts/generate.sh typescript
# Needs `npm ci` first: the generator is the exact @hey-api/openapi-ts version in package-lock.json.
set -euo pipefail
cd "$(dirname "$0")/.."

GENERATOR_VERSION=0.99.0

installed=$(node -p "require('./node_modules/@hey-api/openapi-ts/package.json').version")
if [[ "$installed" != "$GENERATOR_VERSION" ]]; then
  echo "@hey-api/openapi-ts $installed is installed, $GENERATOR_VERSION is pinned. Run npm ci." >&2
  exit 1
fi

log=$(mktemp)
NO_COLOR=1 FORCE_COLOR=0 npx --no-install openapi-ts --file openapi-ts.config.mjs 2>&1 | tee "$log"

if grep -qiE "warning|unsupported|not generated|won't be|too complex|🚨|❗" "$log"; then
  echo "The generator skipped part of the schema; see the warnings above." >&2
  exit 1
fi

npm version "$(cat VERSION)" --no-git-tag-version --allow-same-version >/dev/null

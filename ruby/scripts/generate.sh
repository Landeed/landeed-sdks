#!/usr/bin/env bash
# Regenerates lib/ from openapi.json and VERSION, which the root scripts/generate.sh
# copies here first. Run that one: scripts/generate.sh ruby
# Needs Docker and python3.
set -euo pipefail
cd "$(dirname "$0")/.."

GENERATOR_IMAGE=openapitools/openapi-generator-cli:v7.28.0

# RubyGems spells a pre-release with dots: 1.0.0-alpha.1 is 1.0.0.alpha.1.
gem_version=$(sed -E 's/^([0-9]+\.[0-9]+\.[0-9]+)-/\1./' VERSION | tr -d '[:space:]')

rm -rf lib .openapi-generator
log=$(mktemp)
docker run --rm -u "$(id -u):$(id -g)" -v "$PWD:/local" -w /local "$GENERATOR_IMAGE" generate \
  --input-spec /local/openapi.json \
  --generator-name ruby \
  --library faraday \
  --output /local \
  --ignore-file-override /local/.openapi-generator-ignore \
  --additional-properties "gemName=landeed,moduleName=Landeed,gemVersion=$gem_version" 2>&1 | tee "$log"
rm -rf .openapi-generator

# The generator warns about 3.1 being in beta and about one schema-name lookup that resolves to
# nothing; neither drops output (the coverage check below proves it). Any other warning fails.
if grep -E "WARN|ERROR" "$log" \
  | grep -vE "OpenAPI 3\.1 support is still in beta|Failed to get the schema name: null" | grep .; then
  echo "The generator warned about the schema; see above." >&2
  exit 1
fi

python3 - <<'PY'
import json
import re
from pathlib import Path

doc = json.loads(Path("openapi.json").read_text())
api = "\n".join(p.read_text() for p in Path("lib/landeed/api").glob("*.rb"))
missing = [
    op["operationId"]
    for item in doc["paths"].values()
    for op in item.values()
    if isinstance(op, dict) and "operationId" in op and f"def {op['operationId']}(" not in api
]
models = {p.stem for p in Path("lib/landeed/models").glob("*.rb")}
snake = lambda name: re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", "_", name).lower()
missing += [name for name in doc["components"]["schemas"] if snake(name) not in models]
if missing:
    raise SystemExit(f"The generator dropped part of the schema: {', '.join(missing)}")
PY

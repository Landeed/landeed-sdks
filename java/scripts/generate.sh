#!/usr/bin/env bash
# Regenerates src/main/java from openapi.json and VERSION, which the root scripts/generate.sh
# copies here first. Run that one: scripts/generate.sh java
set -euo pipefail
cd "$(dirname "$0")/.."

GENERATOR_IMAGE=openapitools/openapi-generator-cli:v7.28.0

out=target/openapi-generator
rm -rf "$out"
mkdir -p "$out"
cp .openapi-generator-ignore "$out/"
python3 scripts/prepare_openapi.py openapi.json target/openapi-java.json

log=$(mktemp)
docker run --rm -u "$(id -u):$(id -g)" -v "$PWD:/local" -w /local "$GENERATOR_IMAGE" generate \
  --input-spec target/openapi-java.json \
  --config openapi-generator-java.yaml \
  --output "$out" \
  --global-property apiTests=false,modelTests=false,apiDocs=false,modelDocs=false 2>&1 | tee "$log"

# Every warning is a failure unless it is one of these, which drop nothing:
#   - the generator's notice that its OpenAPI 3.1 support is in beta;
#   - "Failed to get the schema name: null", logged once for any `additionalProperties: false`;
#   - "<Title> (reserved word) cannot be used as model name", for a titled inline parameter
#     schema such as `list`'s, which never becomes a model.
if grep -E "WARN|ERROR" "$log" \
  | grep -vE "OpenAPI 3\.1 support is still in beta|Failed to get the schema name: null|\(reserved word\) cannot be used as model name" \
  | grep -q .; then
  echo "The generator warned about part of the schema; see the warnings above." >&2
  exit 1
fi

rm -rf src/main/java
mkdir -p src/main
cp -R "$out/src/main/java" src/main/java

python3 - <<'PY'
import re
from pathlib import Path

version = Path("VERSION").read_text().strip()
pom = Path("pom.xml")
text, count = re.subn(
    r"(<artifactId>landeed-java</artifactId>\s*<version>)[^<]*(</version>)",
    lambda m: m[1] + version + m[2],
    pom.read_text(),
    count=1,
)
if count != 1:
    raise SystemExit("pom.xml has no landeed-java <version> to stamp")
pom.write_text(text)
PY

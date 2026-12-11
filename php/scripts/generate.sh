#!/usr/bin/env bash
# Regenerates lib/ from openapi.json and VERSION, which the root scripts/generate.sh
# copies here first. Run that one: scripts/generate.sh php
# Needs Docker and python3.
set -euo pipefail
cd "$(dirname "$0")/.."

GENERATOR_IMAGE=openapitools/openapi-generator-cli:v7.28.0

version=$(tr -d '[:space:]' < VERSION)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 scripts/prepare_openapi.py openapi.json "$work/openapi.json"
cp .openapi-generator-ignore "$work/"

log="$work/generate.log"
docker run --rm -u "$(id -u):$(id -g)" -v "$work:/work" "$GENERATOR_IMAGE" generate \
  --input-spec /work/openapi.json \
  --generator-name php \
  --output /work/out \
  --ignore-file-override /work/.openapi-generator-ignore \
  --additional-properties "invokerPackage=Landeed,composerPackageName=landeed/landeed-php,artifactVersion=$version,httpUserAgent=landeed-php/$version,variableNamingConvention=snake_case,licenseName=MIT" \
  2>&1 | tee "$log"

# Any other warning means the generator dropped or changed part of the schema. These two are
# expected: the 3.1 notice, and the enum classes it names after the `match` and `list` properties.
if grep -E "WARN|ERROR" "$log" \
  | grep -vE "OpenAPI 3.1 support is still in beta|(match|list) \(reserved word\) cannot be used as model name" \
  | grep .; then
  echo "The generator skipped or changed part of the schema; see the warnings above." >&2
  exit 1
fi

rm -rf lib
mv "$work/out/lib" lib
cat > lib/Version.php <<PHP
<?php

namespace Landeed;

final class Version
{
    public const VERSION = '$version';
}
PHP

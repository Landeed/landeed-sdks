#!/usr/bin/env bash
# Regenerates the SDKs from openapi.json and VERSION.
#
#   scripts/generate.sh                         # every language, from the committed schema
#   scripts/generate.sh go php                  # only these languages
#   scripts/generate.sh --schema URL|PATH [...] # refresh openapi.json first, e.g.
#                                               # --schema https://api.landeed.com/developer/openapi.json
#
# Each language's own <lang>/scripts/generate.sh reads openapi.json and VERSION from its folder
# (several mount that folder into Docker, where a symlink to the root would not resolve), so
# this copies them in, runs it, and removes the copies.
set -euo pipefail
cd "$(dirname "$0")/.."

LANGUAGES=(python typescript java go dotnet php ruby rust)

if [[ "${1:-}" == "--schema" ]]; then
  source=${2:?--schema needs a URL or a path}
  shift 2
  if [[ "$source" == http* ]]; then
    curl -fsSL "$source" -o openapi.download.json
  else
    cp "$source" openapi.download.json
  fi
  python3 -m json.tool --indent 2 openapi.download.json > openapi.json
  rm openapi.download.json
fi

selected=("$@")
[[ ${#selected[@]} -eq 0 ]] && selected=("${LANGUAGES[@]}")

for lang in "${selected[@]}"; do
  if [[ ! -x "$lang/scripts/generate.sh" ]]; then
    echo "Unknown language '$lang'; expected one of: ${LANGUAGES[*]}" >&2
    exit 1
  fi
done

for lang in "${selected[@]}"; do
  echo "==> $lang"
  cp openapi.json VERSION "$lang/"
  trap 'rm -f "$lang/openapi.json" "$lang/VERSION"' EXIT
  "$lang/scripts/generate.sh"
  rm -f "$lang/openapi.json" "$lang/VERSION"
  trap - EXIT
done

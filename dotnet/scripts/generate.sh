#!/usr/bin/env bash
# Regenerates src/Landeed/Generated from openapi.json and VERSION, which the root scripts/generate.sh
# copies here first. Run that one: scripts/generate.sh dotnet
# Needs Docker and python3; Kiota runs from its pinned image, so no .NET install is needed.
set -euo pipefail
cd "$(dirname "$0")/.."

KIOTA_IMAGE="mcr.microsoft.com/openapi/kiota:1.39.0@sha256:f2bd3d0ac214a87100e31e8066a01b76296e7945c1a4aab30889d5f1a80acbfe"

python3 scripts/prepare_openapi.py openapi.json obj/openapi.kiota.json

# No network: Kiota's update check fails (and is dropped from the log below) and nothing
# reaches its telemetry.
docker pull --quiet "$KIOTA_IMAGE" >/dev/null
log=$(mktemp)
docker run --rm --network none \
  --user "$(id -u):$(id -g)" -e HOME=/tmp \
  -e KIOTA_CLI_TELEMETRY_OPTOUT=true \
  -v "$PWD":/work "$KIOTA_IMAGE" generate \
  --language CSharp \
  --openapi /work/obj/openapi.kiota.json \
  --output /work/src/Landeed/Generated \
  --namespace-name Landeed \
  --class-name LandeedClient \
  --exclude-backward-compatible \
  --clean-output \
  --log-level Warning 2>&1 |
  awk '/^[a-z]+: / { getline next_line; skip = next_line ~ /Unable to check for updates/; if (!skip) print $0 "\n" next_line; next }
       /^ / && skip { next } { skip = 0; print }' | tee "$log"

if grep -qE "^(warn|fail|crit):|Unable to|not supported|was not generated|skipp" "$log"; then
  echo "The generator skipped part of the schema; see the warnings above." >&2
  exit 1
fi
python3 scripts/check_generated.py openapi.json src/Landeed/Generated/Models

python3 - <<'PY'
import re
from pathlib import Path

version = Path("VERSION").read_text().strip()
csproj = Path("src/Landeed/Landeed.csproj")
csproj.write_text(re.sub(r"<Version>[^<]*</Version>", f"<Version>{version}</Version>", csproj.read_text(), count=1))
PY

"""Rewrite openapi.json into the input OpenAPI Generator's java generator handles correctly.

openapi.json stays the API's schema, unchanged; this writes a copy for the generator only:

    python3 scripts/prepare_openapi.py openapi.json target/openapi-java.json

Two kinds of anyOf come out wrong from the java generator, so each becomes an untyped schema:

- A union of scalar types (string | integer, maybe null), as in a document request's `fields`
  values. The generator wraps it in a class whose deserializer tries String first, and Jackson
  coerces 45 to "45". It becomes Object: a String, Integer or Long, as the JSON had it.
- A union of array types (StateCandidate[] | AddressCandidate[] | FieldCandidate[]). The
  generator tries each element type in turn, and with unknown properties ignored the first
  always matches, so every list comes back as the first type with its other fields lost. It
  becomes a list of Object (maps), to be converted by the caller.

The rewrite is deterministic: the same input always gives the same output, byte for byte.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

SCALARS = {"string", "integer", "number", "boolean"}
KEPT = ("title", "description")


def branch_type(branch: dict[str, Any]) -> str | None:
    if "$ref" in branch or "anyOf" in branch or "oneOf" in branch or "allOf" in branch:
        return None
    kind = branch.get("type")
    return kind if isinstance(kind, str) else None


def rewrite(node: Any) -> Any:
    if isinstance(node, list):
        return [rewrite(item) for item in node]
    if not isinstance(node, dict):
        return node
    node = {key: rewrite(value) for key, value in node.items()}
    branches = node.get("anyOf")
    if not isinstance(branches, list):
        return node
    kinds = [branch_type(branch) for branch in branches if isinstance(branch, dict)]
    if len(kinds) != len(branches) or None in kinds:
        return node
    present = [kind for kind in kinds if kind != "null"]
    kept = {key: node[key] for key in KEPT if key in node}
    if len(set(present)) >= 2 and set(present) <= SCALARS:
        return kept
    if len(present) >= 2 and set(present) == {"array"}:
        return {"type": "array", "items": {}, **kept}
    return node


def main() -> None:
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    doc = rewrite(json.loads(source.read_text()))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()

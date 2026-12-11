"""Rewrite openapi.json into the input Kiota generates from (obj/openapi.kiota.json).

openapi.json stays exactly what the API serves; this only works around how Kiota 1.39 reads
OpenAPI 3.1, so the C# it generates matches the schema:

1. A nullable value is `anyOf: [X, {"type": "null"}]` in 3.1. Kiota turns each one into a
   wrapper class (`DocumentRequest_address_idMember1`, ...) instead of a nullable `X`. Every
   generated C# property is nullable already, so the null member is dropped and a single
   remaining member replaces the `anyOf`.
2. A model reached only through an array inside an `anyOf` comes out with no properties.
   `anyOf` of arrays becomes an array of `anyOf` items, which Kiota does generate.
3. `integer` without a format becomes `int` (32 bits) in C#, but the API's ids and amounts
   are 64-bit (Python ints, Postgres bigints), so it is given `format: int64` (`long`).

Deterministic: same input, same output, keys in their original order.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

NULL = {"type": "null"}
ANNOTATIONS = ("title", "description", "default", "deprecated", "examples")


def collapse(node: dict[str, Any], key: str) -> dict[str, Any]:
    members = [m for m in node[key] if m != NULL]
    extra = {k: v for k, v in node.items() if k != key}
    if len(members) == 1:
        (member,) = members
        if "$ref" in member:
            merged = {"$ref": member["$ref"]}
            if "description" in extra:
                merged["description"] = extra["description"]
            return merged
        merged = dict(member)
        for k in ANNOTATIONS:
            if k in extra and k not in merged:
                merged[k] = extra[k]
        return merged
    if members and all(m.get("type") == "array" and set(m) <= {"type", "items"} for m in members):
        return {"type": "array", "items": {key: [m["items"] for m in members]}, **extra}
    return {key: members, **extra}


def rewrite(node: Any) -> Any:
    if isinstance(node, list):
        return [rewrite(v) for v in node]
    if not isinstance(node, dict):
        return node
    node = {k: rewrite(v) for k, v in node.items()}
    for key in ("anyOf", "oneOf"):
        if key in node and "discriminator" not in node:
            node = collapse(node, key)
            break
    if node.get("type") == "integer" and "format" not in node:
        node["format"] = "int64"
    return node


def main() -> None:
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    doc = json.loads(source.read_text())
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(rewrite(doc), indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()

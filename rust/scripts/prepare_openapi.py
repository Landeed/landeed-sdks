"""Rewrite the OpenAPI 3.1 schema as 3.0.3 for progenitor, which reads only 3.0.

    python3 scripts/prepare_openapi.py openapi.json OUT.json

The committed openapi.json stays as the API serves it; only the generator sees the output.

- anyOf [X, {type: null}] becomes X with nullable: true ({allOf: [X], nullable: true} for a $ref);
- any other anyOf becomes oneOf: its alternatives are distinct types (a string or an integer,
  or a list of one kind of candidate), and progenitor reads anyOf as a struct of optional,
  flattened parts, which fails for anything but objects; oneOf gives an untagged enum;
- an optional parameter isn't also nullable: leaving it out already sends nothing, and
  progenitor would make it Option<Option<T>>, which doesn't compile for a header;
- const becomes a one-value enum;
- integer bounds become integers, and bounds outside i64 are dropped;
- propertyNames, which 3.0 doesn't have, is dropped;
- additionalProperties: false is dropped: progenitor turns it into serde's deny_unknown_fields,
  and a field the API adds to a response would then break every released client;
- title is dropped: progenitor names inline types after it, so a field titled "Product" would
  collide with the Product model. Types are named after their component or operation instead.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

I64_MIN, I64_MAX = -(2**63), 2**63 - 1


def is_null(schema: Any) -> bool:
    return isinstance(schema, dict) and schema.get("type") == "null"


def nullable(inner: dict[str, Any], siblings: dict[str, Any]) -> dict[str, Any]:
    if "$ref" in inner:
        return {**siblings, "allOf": [inner], "nullable": True}
    return {**inner, **siblings, "nullable": True}


NAMED = {"properties", "schemas", "paths", "responses", "content", "securitySchemes", "mapping"}


def convert(node: Any) -> Any:
    if isinstance(node, list):
        return [convert(item) for item in node]
    if not isinstance(node, dict):
        return node

    node = {
        key: {name: convert(item) for name, item in value.items()}
        if key in NAMED and isinstance(value, dict)
        else convert(value)
        for key, value in node.items()
        if key not in {"propertyNames", "title"}
    }

    if "in" in node and isinstance(node.get("schema"), dict) and not node.get("required"):
        node["schema"].pop("nullable", None)

    if node.get("additionalProperties") is False:
        del node["additionalProperties"]

    if "const" in node:
        node["enum"] = [node.pop("const")]

    if node.get("type") == "integer":
        for bound in ("minimum", "maximum"):
            if bound in node:
                value = int(node[bound])
                if I64_MIN <= value <= I64_MAX:
                    node[bound] = value
                else:
                    del node[bound]

    variants = node.get("anyOf")
    if isinstance(variants, list):
        rest = [v for v in variants if not is_null(v)]
        siblings = {key: value for key, value in node.items() if key != "anyOf"}
        if len(rest) == 1:
            return nullable(rest[0], siblings)
        node = {**siblings, "oneOf": rest}
        if len(rest) < len(variants):
            node["nullable"] = True

    return node


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    doc = json.loads(Path(sys.argv[1]).read_text())
    doc["paths"] = convert(doc["paths"])
    doc["components"] = convert(doc["components"])
    doc["openapi"] = "3.0.3"
    Path(sys.argv[2]).write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()

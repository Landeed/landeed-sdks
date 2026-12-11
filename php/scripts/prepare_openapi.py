"""Rewrite openapi.json into what OpenAPI Generator's php generator handles, for generation only.

The committed openapi.json stays exactly as the API serves it; scripts/generate.sh feeds the
generator this script's output instead. PHP has no union types the generator can (de)serialize,
so:

- a union of scalar types (`anyOf: [string, integer]`, with or without null) becomes an
  untyped schema, which the generator maps to `mixed`;
- a union of arrays (`anyOf: [array of A, array of B]`) becomes one array of the union of A and B;
- a union of objects (`oneOf: [A, B, C]`, discriminated or not) becomes one object with every
  member's properties, required only where every member requires them. The generator would
  merge them itself, but it keeps only the last member's version of a property both declare,
  so a discriminator (`const: "resolved"` in one member, `const: "incomplete"` in another)
  would reject every response but the last member's. Here such a property becomes the enum of
  all its values, and a property whose members are different objects becomes their union;
- a `default` next to a `$ref` is dropped: the generator can't write an object literal in PHP,
  and the server applies the default anyway;
- `additionalProperties: false` is dropped: the generated models ignore it, and under 3.1 the
  generator warns about every schema that has it ("Failed to get the schema name: null").

Nullable unions of one type (`anyOf: [X, null]`) are left alone: the generator reads those.
Any other union stops the script, so a schema change it can't handle fails generation.

    python3 scripts/prepare_openapi.py openapi.json OUT.json
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

SCALARS = {"string", "integer", "number", "boolean"}
KEEP = ("title", "description")
NULL = {"type": "null"}


def key(schema: Any) -> str:
    return json.dumps(schema, sort_keys=True)


def unique(schemas: list[Any]) -> list[Any]:
    seen: dict[str, Any] = {}
    for schema in schemas:
        seen.setdefault(key(schema), schema)
    return list(seen.values())


def pascal(name: str) -> str:
    return "".join(part[:1].upper() + part[1:] for part in name.replace("-", "_").split("_") if part)


def split_null(schema: dict[str, Any]) -> tuple[dict[str, Any], bool]:
    members = schema.get("anyOf")
    if members and NULL in members:
        present = [member for member in members if member != NULL]
        if len(present) == 1:
            return {**{k: schema[k] for k in KEEP if k in schema}, **present[0]}, True
    return schema, False


def with_null(schema: dict[str, Any], nullable: bool) -> dict[str, Any]:
    if not nullable:
        return schema
    kept = {k: schema[k] for k in KEEP if k in schema}
    return {**kept, "anyOf": [{k: v for k, v in schema.items() if k not in KEEP}, NULL]}


class Preparer:
    def __init__(self, doc: dict[str, Any]) -> None:
        self.components: dict[str, Any] = doc.get("components", {}).get("schemas", {})
        self.unhandled: list[str] = []
        self.resolved: dict[str, dict[str, Any]] = {}
        self.resolving: set[str] = set()

    def component(self, schema: dict[str, Any]) -> str | None:
        ref = schema.get("$ref")
        if isinstance(ref, str) and ref.startswith("#/components/schemas/"):
            return ref.rsplit("/", 1)[-1]
        return None

    def resolve(self, schema: dict[str, Any]) -> dict[str, Any]:
        name = self.component(schema)
        if name is None:
            return schema
        if name not in self.resolved:
            if name in self.resolving:
                raise SystemExit(f"Unsupported union: {name} contains itself")
            self.resolving.add(name)
            self.resolved[name] = self.rewrite(self.components[name])
            self.resolving.discard(name)
        return self.resolved[name]

    def is_object(self, schema: dict[str, Any]) -> bool:
        name = self.component(schema)
        return "properties" in (self.components[name] if name else schema)

    def merge_property(self, name: str, variants: list[dict[str, Any]]) -> dict[str, Any]:
        variants = unique(variants)
        if len(variants) == 1:
            return variants[0]
        split = [split_null(variant) for variant in variants]
        nullable = any(is_nullable for _, is_nullable in split)
        cores = unique([core for core, _ in split])
        title = {"title": cores[0]["title"]} if "title" in cores[0] else {}
        if len(cores) == 1:
            return with_null(cores[0], nullable)
        if all(core.get("type") == "string" and ("const" in core or "enum" in core) for core in cores):
            values: list[str] = []
            for core in cores:
                for value in core["enum"] if "enum" in core else [core["const"]]:
                    if value not in values:
                        values.append(value)
            return with_null({**title, "type": "string", "enum": values}, nullable)
        if all(self.is_object(core) for core in cores):
            return with_null(self.merge_objects(cores, cores[0].get("title", pascal(name))), nullable)
        return title

    def merge_objects(self, members: list[dict[str, Any]], title: str) -> dict[str, Any]:
        resolved = [self.resolve(member) for member in members]
        variants: dict[str, list[dict[str, Any]]] = {}
        for member in resolved:
            for name, schema in member["properties"].items():
                variants.setdefault(name, []).append(schema)
        required = [
            name
            for name in variants
            if all(name in member["properties"] and name in member.get("required", []) for member in resolved)
        ]
        merged: dict[str, Any] = {
            "title": title,
            "type": "object",
            "properties": {name: self.merge_property(name, schemas) for name, schemas in variants.items()},
        }
        if required:
            merged["required"] = required
        return merged

    def rewrite(self, node: Any) -> Any:
        if isinstance(node, list):
            return [self.rewrite(item) for item in node]
        if not isinstance(node, dict):
            return node
        node = {k: self.rewrite(v) for k, v in node.items()}

        if "$ref" in node and "default" in node:
            del node["default"]
        if node.get("additionalProperties") is False:
            del node["additionalProperties"]

        members = node.get("anyOf", node.get("oneOf"))
        if members is None:
            return node
        present = [member for member in members if member != NULL]
        if len(present) < 2:
            return node
        nullable = len(present) < len(members)
        kept = {k: node[k] for k in KEEP if k in node}

        if all(member.get("type") in SCALARS and "$ref" not in member for member in present):
            return kept

        if all(member.get("type") == "array" and "items" in member for member in present):
            items = {"oneOf": [member["items"] for member in present]}
            if "title" in node:
                items["title"] = node["title"].removesuffix("s")
            return with_null({**kept, "type": "array", "items": self.rewrite(items)}, nullable)

        if all(self.is_object(member) for member in present):
            return with_null(self.merge_objects(present, node.get("title", "Union")), nullable)

        self.unhandled.append(key(node))
        return node


def main() -> None:
    source, target = sys.argv[1:3]
    doc = json.loads(Path(source).read_text())
    preparer = Preparer(doc)
    prepared = preparer.rewrite(doc)
    if preparer.unhandled:
        for union in unique(preparer.unhandled):
            print(f"Unsupported union: {union}", file=sys.stderr)
        sys.exit(1)
    Path(target).write_text(json.dumps(prepared, indent=2) + "\n")


if __name__ == "__main__":
    main()

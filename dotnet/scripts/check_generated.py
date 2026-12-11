"""Fail when Kiota left part of the schema out of the generated C#.

Kiota drops a model or a property without a warning (see prepare_openapi.py for the cases
this schema hit), so after every generation each component schema must have its class,
each property its deserializer and each enum value its member.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> None:
    spec, models = json.loads(Path(sys.argv[1]).read_text()), Path(sys.argv[2])
    problems: list[str] = []
    for name, schema in spec.get("components", {}).get("schemas", {}).items():
        path = models / f"{name}.cs"
        if not path.exists():
            problems.append(f"no model for schema {name}")
            continue
        source = path.read_text()
        problems += [
            f"{name}.{prop} has no property"
            for prop in schema.get("properties", {})
            if f'{{ "{prop}", n =>' not in source
        ]
        problems += [
            f"{name} has no enum member {value}"
            for value in schema.get("enum", [])
            if f'[EnumMember(Value = "{value}")]' not in source
        ]
    for problem in problems:
        print(problem, file=sys.stderr)
    if problems:
        sys.exit(f"The generated code is missing {len(problems)} part(s) of the schema.")


if __name__ == "__main__":
    main()

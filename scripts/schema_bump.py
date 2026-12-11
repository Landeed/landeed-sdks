"""Version the SDK by what changed in the developer API's OpenAPI schema.

Every SDK in this repository (python, typescript, java, go, dotnet, php, ruby, rust) is
generated from the one openapi.json and released at the one version in VERSION, as semver
(1.4.0, or 1.0.0-alpha.1 before a first stable release); each language's generate.sh writes
it into that language's manifest.

    python3 scripts/schema_bump.py classify OLD.json NEW.json   # print major|minor|patch|none, reasons on stderr
    python3 scripts/schema_bump.py apply OLD.json NEW.json      # also bump VERSION by that level
    python3 scripts/schema_bump.py check OLD.json OLD_VERSION   # fail if VERSION is too low for openapi.json's change

major: something a caller relies on went away or got stricter (an operation, a response
field, a parameter, a newly required request field, an enum value). minor: something was
added. patch: anything else that changed the document. A new API version (info.version)
moves the SDK to that major; a breaking change without one still bumps the major, so no
release breaks a caller inside a major. A pre-release only counts up its number
(1.0.0-alpha.1 -> 1.0.0-alpha.2); leaving pre-release is a deliberate edit to VERSION.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
VERSION_FILE = ROOT / "VERSION"
METHODS = {"get", "put", "post", "delete", "patch", "head", "options"}
RANK = {"none": 0, "patch": 1, "minor": 2, "major": 3}
SEMVER = re.compile(r"^(\d+)\.(\d+)\.(\d+)(?:-([a-z]+)\.(\d+))?$")


def operations(doc: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {
        f"{method.upper()} {path}": op
        for path, item in doc.get("paths", {}).items()
        for method, op in item.items()
        if method in METHODS
    }


def schemas(doc: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return doc.get("components", {}).get("schemas", {})


def required_params(op: dict[str, Any]) -> set[tuple[str, str]]:
    return {(p["in"], p["name"]) for p in op.get("parameters", []) if p.get("required")}


def all_params(op: dict[str, Any]) -> set[tuple[str, str]]:
    return {(p["in"], p["name"]) for p in op.get("parameters", [])}


def refs(node: Any) -> set[str]:
    found: set[str] = set()
    if isinstance(node, dict):
        ref = node.get("$ref")
        if isinstance(ref, str):
            found.add(ref.rsplit("/", 1)[-1])
        for value in node.values():
            found |= refs(value)
    elif isinstance(node, list):
        for value in node:
            found |= refs(value)
    return found


def closure(names: set[str], components: dict[str, dict[str, Any]]) -> set[str]:
    seen: set[str] = set()
    stack = list(names)
    while stack:
        name = stack.pop()
        if name in seen or name not in components:
            continue
        seen.add(name)
        stack.extend(refs(components[name]) - seen)
    return seen


def usage(doc: dict[str, Any]) -> tuple[set[str], set[str]]:
    """Schemas reachable from request bodies and parameters, and from responses."""
    components = schemas(doc)
    request: set[str] = set()
    response: set[str] = set()
    for op in operations(doc).values():
        request |= refs(op.get("requestBody", {})) | refs(op.get("parameters", []))
        response |= refs(op.get("responses", {}))
    return closure(request, components), closure(response, components)


def api_major(doc: dict[str, Any]) -> str:
    return str(doc.get("info", {}).get("version", "")).split(".")[0]


def compare(old: dict[str, Any], new: dict[str, Any]) -> tuple[str, list[str]]:
    reasons: list[tuple[str, str]] = []

    def note(level: str, text: str) -> None:
        reasons.append((level, text))

    if api_major(old) != api_major(new):
        note("major", f"API version {api_major(old)} -> {api_major(new)}")

    old_ops, new_ops = operations(old), operations(new)
    for key in sorted(old_ops.keys() - new_ops.keys()):
        note("major", f"removed operation {key}")
    for key in sorted(new_ops.keys() - old_ops.keys()):
        note("minor", f"added operation {key}")
    for key in sorted(old_ops.keys() & new_ops.keys()):
        before, after = old_ops[key], new_ops[key]
        if before.get("operationId") != after.get("operationId"):
            note("major", f"{key}: renamed {before.get('operationId')} -> {after.get('operationId')}")
        for param in sorted(all_params(before) - all_params(after)):
            note("major", f"{key}: removed parameter {param[1]} ({param[0]})")
        for param in sorted(required_params(after) - required_params(before)):
            note("major", f"{key}: parameter {param[1]} ({param[0]}) is now required")
        for param in sorted(all_params(after) - all_params(before) - required_params(after)):
            note("minor", f"{key}: added optional parameter {param[1]} ({param[0]})")

    old_schemas, new_schemas = schemas(old), schemas(new)
    _, old_resp = usage(old)
    new_req, _ = usage(new)
    for name in sorted(old_schemas.keys() - new_schemas.keys()):
        note("major", f"removed model {name}")
    for name in sorted(new_schemas.keys() - old_schemas.keys()):
        note("minor", f"added model {name}")
    for name in sorted(old_schemas.keys() & new_schemas.keys()):
        before, after = old_schemas[name], new_schemas[name]
        before_props, after_props = before.get("properties", {}), after.get("properties", {})
        before_required, after_required = set(before.get("required", [])), set(after.get("required", []))
        for prop in sorted(before_props.keys() - after_props.keys()):
            note("major", f"{name}: removed field {prop}")
        for prop in sorted(after_props.keys() - before_props.keys()):
            if prop in after_required and name in new_req:
                note("major", f"{name}: added required request field {prop}")
            else:
                note("minor", f"{name}: added field {prop}")
        for prop in sorted((after_required - before_required) & before_props.keys()):
            if name in new_req:
                note("major", f"{name}: request field {prop} is now required")
        for prop in sorted((before_required - after_required) & after_props.keys()):
            if name in old_resp:
                note("major", f"{name}: response field {prop} is no longer always present")
            else:
                note("minor", f"{name}: field {prop} is now optional")
        for prop in sorted(before_props.keys() & after_props.keys()):
            if before_props[prop] != after_props[prop]:
                note("minor", f"{name}.{prop}: definition changed, check it")
        before_enum, after_enum = set(before.get("enum", [])), set(after.get("enum", []))
        if before_enum - after_enum:
            note("major", f"{name}: removed values {sorted(before_enum - after_enum)}")
        if after_enum - before_enum:
            level = "major" if name in old_resp else "minor"
            note(level, f"{name}: added values {sorted(after_enum - before_enum)}")

    if not reasons and old != new:
        note("patch", "documentation or metadata changed")

    level = max((lvl for lvl, _ in reasons), key=RANK.__getitem__, default="none")
    return level, [f"[{lvl}] {text}" for lvl, text in reasons]


def parse(version: str) -> tuple[int, int, int, str | None, int]:
    match = SEMVER.match(version.strip())
    if match is None:
        sys.exit(f"VERSION {version!r} is not X.Y.Z or X.Y.Z-<label>.N")
    major, minor, patch, label, number = match.groups()
    return int(major), int(minor), int(patch), label, int(number or 0)


def order(version: str) -> tuple[int, int, int, int, str, int]:
    major, minor, patch, label, number = parse(version)
    return major, minor, patch, 0 if label else 1, label or "", number


def bump(version: str, level: str, new_api_major: str) -> str:
    major, minor, patch, label, number = parse(version)
    if level == "none":
        return version
    if label:
        return f"{major}.{minor}.{patch}-{label}.{number + 1}"
    if new_api_major.isdigit() and int(new_api_major) > major:
        return f"{int(new_api_major)}.0.0"
    if level == "major":
        return f"{major + 1}.0.0"
    if level == "minor":
        return f"{major}.{minor + 1}.0"
    return f"{major}.{minor}.{patch + 1}"


def load(path: str) -> dict[str, Any]:
    return json.loads(Path(path).read_text())


def main() -> None:
    if len(sys.argv) != 4 or sys.argv[1] not in {"classify", "apply", "check"}:
        sys.exit(__doc__)
    command, old_path, arg = sys.argv[1:]
    current = VERSION_FILE.read_text().strip()

    if command == "check":
        base_version = Path(arg).read_text().strip() if Path(arg).is_file() else arg
        level, reasons = compare(load(old_path), load(str(ROOT / "openapi.json")))
        for reason in reasons:
            print(reason, file=sys.stderr)
        needed = bump(base_version, level, api_major(load(str(ROOT / "openapi.json"))))
        print(f"schema change: {level}; VERSION {base_version} -> {current}; needs >= {needed}")
        if order(current) < order(needed):
            sys.exit(
                f"A {level} schema change needs VERSION >= {needed}. Run: python3 scripts/schema_bump.py apply <old openapi.json> openapi.json"
            )
        return

    new = load(arg)
    level, reasons = compare(load(old_path), new)
    print(level)
    for reason in reasons:
        print(reason, file=sys.stderr)
    if command == "apply":
        target = bump(current, level, api_major(new))
        VERSION_FILE.write_text(target + "\n")
        print(f"VERSION {current} -> {target}", file=sys.stderr)


if __name__ == "__main__":
    main()

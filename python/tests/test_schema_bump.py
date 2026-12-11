import copy
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("schema_bump", ROOT / "scripts" / "schema_bump.py")
assert spec and spec.loader
schema_bump = importlib.util.module_from_spec(spec)
spec.loader.exec_module(schema_bump)


@pytest.fixture
def doc() -> dict[str, Any]:
    return json.loads((ROOT / "openapi.json").read_text())


def test_identical_schemas_need_no_release(doc: dict[str, Any]) -> None:
    assert schema_bump.compare(doc, copy.deepcopy(doc))[0] == "none"


def test_a_description_change_is_a_patch(doc: dict[str, Any]) -> None:
    new = copy.deepcopy(doc)
    new["info"]["description"] = "Now with words."
    assert schema_bump.compare(doc, new)[0] == "patch"


def test_a_new_operation_is_a_minor(doc: dict[str, Any]) -> None:
    new = copy.deepcopy(doc)
    new["paths"]["/new-thing"] = {"get": {"operationId": "new_thing", "responses": {}}}
    assert schema_bump.compare(doc, new)[0] == "minor"


def test_a_new_optional_response_field_is_a_minor(doc: dict[str, Any]) -> None:
    new = copy.deepcopy(doc)
    new["components"]["schemas"]["Product"]["properties"]["extra"] = {"type": "string"}
    assert schema_bump.compare(doc, new)[0] == "minor"


def test_a_removed_operation_is_a_major(doc: dict[str, Any]) -> None:
    new = copy.deepcopy(doc)
    del new["paths"]["/pricing"]
    assert schema_bump.compare(doc, new)[0] == "major"


def test_a_removed_field_is_a_major(doc: dict[str, Any]) -> None:
    new = copy.deepcopy(doc)
    del new["components"]["schemas"]["Product"]["properties"]["name"]
    assert schema_bump.compare(doc, new)[0] == "major"


def test_a_newly_required_request_field_is_a_major(doc: dict[str, Any]) -> None:
    new = copy.deepcopy(doc)
    new["components"]["schemas"]["DocumentRequestRequest"]["required"].append("address_id")
    assert schema_bump.compare(doc, new)[0] == "major"


@pytest.mark.parametrize(
    ("version", "level", "api_major", "expected"),
    [
        ("1.2.3", "none", "1", "1.2.3"),
        ("1.2.3", "patch", "1", "1.2.4"),
        ("1.2.3", "minor", "1", "1.3.0"),
        ("1.2.3", "major", "1", "2.0.0"),
        ("2.0.0", "minor", "1", "2.1.0"),
        ("1.2.3", "major", "3", "3.0.0"),
        ("1.0.0-alpha.1", "none", "1", "1.0.0-alpha.1"),
        ("1.0.0-alpha.1", "patch", "1", "1.0.0-alpha.2"),
        ("1.0.0-alpha.1", "major", "1", "1.0.0-alpha.2"),
    ],
)
def test_bump(version: str, level: str, api_major: str, expected: str) -> None:
    assert schema_bump.bump(version, level, api_major) == expected


def test_a_release_sorts_after_its_pre_releases() -> None:
    assert schema_bump.order("1.0.0-alpha.2") > schema_bump.order("1.0.0-alpha.1")
    assert schema_bump.order("1.0.0") > schema_bump.order("1.0.0-alpha.9")
    assert schema_bump.order("1.0.1-alpha.1") > schema_bump.order("1.0.0")


def test_check_fails_a_version_too_low_for_the_change(
    doc: dict[str, Any], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    old = copy.deepcopy(doc)
    del old["paths"]["/pricing"]
    (tmp_path / "old.json").write_text(json.dumps(old))
    current = schema_bump.VERSION_FILE.read_text().strip()
    monkeypatch.setattr(sys, "argv", ["schema_bump.py", "check", str(tmp_path / "old.json"), current])
    with pytest.raises(SystemExit) as raised:
        schema_bump.main()
    assert "needs VERSION" in str(raised.value)

import json
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = REPO_ROOT / "DOCUMENTATION" / "artifact_manifest.json"
SCHEMA_PATH = REPO_ROOT / "DOCUMENTATION" / "artifact_manifest.schema.json"

REQUIRED_TOP_LEVEL_KEYS = {"version", "artifacts"}
REQUIRED_ARTIFACT_KEYS = {"artifact_id", "path", "tier", "owner", "consumers"}
ALLOWED_TIERS = {"tier1", "tier2", "tier3"}
REQUIRED_ARTIFACT_NAMES = {
    "COMPREHENSIVE_CONTENT_SCAN.csv",
    "COMPREHENSIVE_SCAN_RESULTS.csv",
    "DISCOVERED_CONTENT.csv",
    "CONTENT_SCAN_SUMMARY.md",
    "COMPREHENSIVE_SCAN_SUMMARY.md",
}


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def test_manifest_and_schema_files_exist() -> None:
    assert MANIFEST_PATH.exists(), "artifact_manifest.json is missing"
    assert SCHEMA_PATH.exists(), "artifact_manifest.schema.json is missing"


def test_manifest_has_required_contract_shape() -> None:
    manifest = _load_json(MANIFEST_PATH)

    assert REQUIRED_TOP_LEVEL_KEYS.issubset(manifest.keys())
    assert isinstance(manifest["artifacts"], list)

    artifacts_by_id = {
        artifact["artifact_id"]: artifact for artifact in manifest["artifacts"]
    }
    assert REQUIRED_ARTIFACT_NAMES.issubset(artifacts_by_id.keys())

    for artifact in manifest["artifacts"]:
        assert REQUIRED_ARTIFACT_KEYS.issubset(artifact.keys())
        assert artifact["tier"] in ALLOWED_TIERS
        assert isinstance(artifact["consumers"], list)


def test_schema_declares_expected_required_fields() -> None:
    schema = _load_json(SCHEMA_PATH)

    assert schema["type"] == "object"
    assert REQUIRED_TOP_LEVEL_KEYS.issubset(set(schema["required"]))

    artifact_required = set(schema["properties"]["artifacts"]["items"]["required"])
    assert REQUIRED_ARTIFACT_KEYS.issubset(artifact_required)

    tier_enum = schema["properties"]["artifacts"]["items"]["properties"]["tier"]["enum"]
    assert set(tier_enum) == ALLOWED_TIERS

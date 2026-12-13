import json
from pathlib import Path


def test_schema_is_json_object():
    path = Path(__file__).resolve().parents[1] / "schema" / "events.schema.json"
    assert isinstance(json.loads(path.read_text(encoding="utf-8")), dict)

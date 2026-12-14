import csv
import json
import sys

import pytest
from jsonschema import ValidationError

from pipeline.compare_labels import ROOT, SCHEMA, VALIDATOR


def labels(role):
    data = json.loads((ROOT / "data/labels/TEMPLATE_human.json").read_text(encoding="utf-8"))
    data["test_id"] = "DEMO"
    data["events"] = [{
        "type": "gas_venting", "labeler": role, "labeler_version": "demo",
        "confidence": 0.8, "note": "Sentetik", "frame_start": 0, "frame_end": None,
        "t_start_s": 0, "t_end_s": None,
    }]
    return data


def test_template_and_legacy():
    VALIDATOR.check_schema(SCHEMA)
    template = json.loads((ROOT / "data/labels/TEMPLATE_human.json").read_text(encoding="utf-8"))
    VALIDATOR.validate(template)
    assert template["events"] == [] and template["schema_version"] == "1.1"
    data = labels("human")
    VALIDATOR.validate(data)
    for key in ("schema_version", "video_fps", "video_url"):
        del data[key]
    for key in ("frame_start", "frame_end", "labeler_version"):
        del data["events"][0][key]
    VALIDATOR.validate(data)


@pytest.mark.parametrize("key", ["video_fps", "video_url", "frame_start", "frame_end", "labeler_version"])
def test_required(key):
    data = labels("human")
    del (data if key in data else data["events"][0])[key]
    with pytest.raises(ValidationError):
        VALIDATOR.validate(data)


@pytest.mark.parametrize("key,value", [
    ("frame_start", -1), ("frame_end", 1.5), ("labeler_version", ""),
    ("labeler", "other"), ("type", "other"), ("video_fps", 0), ("schema_version", "2"),
])
def test_invalid(key, value):
    data = labels("human")
    (data if key in data else data["events"][0])[key] = value
    with pytest.raises(ValidationError):
        VALIDATOR.validate(data)


def demo(folder):
    a, h = labels("astra"), labels("human")
    a0, h0 = a["events"][0], h["events"][0]
    a["events"] = [dict(a0, t_start_s=2), dict(a0, t_start_s=0.02, frame_start=2),
                   dict(a0, type="ejection", t_start_s=0.5, frame_start=None),
                   dict(a0, type="casing_rupture", t_start_s=1, frame_start=100)]
    h["events"].append(dict(h0, type="ejection", t_start_s=0.53, frame_start=53))
    for name, data in (("a.json", a), ("b.json", h)):
        (folder / name).write_text(json.dumps(data), encoding="utf-8")


@pytest.mark.parametrize("options", [[], ["--tol-ms", "20"], ["--tol-ms", "0"]])
def test_cli(tmp_path, options, monkeypatch, capsys):
    from pipeline.compare_labels import main

    demo(tmp_path)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sys, "argv", ["compare_labels", "a.json", "b.json", *options])
    main()
    assert "gas_venting" in capsys.readouterr().out
    with (tmp_path / "data/labels/compare_DEMO.csv").open(encoding="utf-8") as stream:
        gas, winding, eject, casing = csv.DictReader(stream)
    assert (gas["delta_ms"], gas["delta_frames"]) == ("20", "2")
    assert (eject["delta_ms"], eject["delta_frames"]) == ("-30", "")
    assert winding["both"] == "False" and winding["delta_ms"] == ""
    assert casing["astra"] == "True" and casing["human"] == "False"
    assert gas["astra_license"] and gas["human_attribution"]
    if options:
        assert gas["within_tol"] == str(options[-1] == "20")
        assert eject["within_tol"] == "False" and casing["within_tol"] == ""
    else:
        assert "within_tol" not in gas and "tol_ms" not in gas


@pytest.mark.parametrize("field,value", [
    ("test_id", "DIFFERENT"), ("video_url", "https://example.invalid/other"),
    ("labeler", "astra"),
])
def test_reject_mismatch(tmp_path, monkeypatch, field, value):
    from pipeline.compare_labels import main

    demo(tmp_path)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sys, "argv", ["compare_labels", "a.json", "b.json"])
    path = tmp_path / "b.json"
    data = json.loads(path.read_text())
    if field == "labeler":
        data["events"][0][field] = value
    elif field == "video_url":
        data[field] = data["source"][field] = value
    else:
        data[field] = value
    path.write_text(json.dumps(data))
    with pytest.raises(SystemExit) as error:
        main()
    assert error.value.code == 2
    assert not (tmp_path / "data/labels/compare_DEMO.csv").exists()


@pytest.mark.parametrize("visibility", [
    {"unknown_event": "out_of_view"},
    {"ejection": "unknown_status"},
    {"ejection": None},
    ["not_observed"],
])
def test_invalid_visibility(visibility):
    data = labels("human")
    data["event_visibility"] = visibility
    with pytest.raises(ValidationError):
        VALIDATOR.validate(data)


def test_visibility_conflict(tmp_path):
    from pipeline.compare_labels import load_labels

    data = labels("human")
    data["event_visibility"] = {"gas_venting": "not_observed"}
    path = tmp_path / "conflict.json"
    path.write_text(json.dumps(data))
    with pytest.raises(ValueError, match="gas_venting"):
        load_labels(path, "human")


def test_visibility_output(tmp_path, monkeypatch, capsys):
    from pipeline.compare_labels import main

    a, h = labels("astra"), labels("human")
    a["event_visibility"] = {"ejection": "out_of_view"}
    h["events"].append(dict(h["events"][0], type="ejection"))
    h["event_visibility"] = {"winding_collapse": "not_observed"}
    monkeypatch.chdir(tmp_path)
    for name, data in (("a.json", a), ("h.json", h)):
        (tmp_path / name).write_text(json.dumps(data))
    monkeypatch.setattr(sys, "argv", ["compare_labels", "a.json", "h.json", "--tol-ms", "50"])
    main()
    lines = capsys.readouterr().out.splitlines()
    assert any(line.startswith("ejection") and "kadraj dışı" in line for line in lines)
    assert any(line.startswith("winding_collapse") and "görülmedi" in line for line in lines)
    assert any(line.startswith("casing_rupture") and "—" in line for line in lines)
    with (tmp_path / "data/labels/compare_DEMO.csv").open(encoding="utf-8") as stream:
        gas, winding, eject, casing = csv.DictReader(stream)
    assert gas["delta_ms"] == "0" and gas["within_tol"] == "True"
    assert winding["human_visibility"] == "not_observed"
    assert eject["astra_visibility"] == "out_of_view" and eject["human"] == "True"
    assert casing["astra_visibility"] == casing["human_visibility"] == ""
    for row in (winding, eject, casing):
        assert row["delta_ms"] == row["delta_frames"] == row["within_tol"] == ""


@pytest.mark.parametrize("ms,expected", [(-51, False), (-50, True), (50, True), (51, False)])
def test_pilot_tolerance(ms, expected):
    from decimal import Decimal
    from pipeline.compare_labels import compare

    a = {"gas_venting": {"t_start_s": Decimal(1) + Decimal(ms) / 1000}}
    h = {"gas_venting": {"t_start_s": 1}}
    row = next(r for r in compare(a, h, 50) if r["type"] == "gas_venting")
    assert row["within_tol"] is expected

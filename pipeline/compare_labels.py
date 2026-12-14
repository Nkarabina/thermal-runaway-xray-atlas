"""Astra ve insan etiketlerinin ilk başlangıçlarını karşılaştır."""

import argparse
import csv
import json
import re
from decimal import Decimal, InvalidOperation
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schema/events.schema.json").read_text(encoding="utf-8"))
VALIDATOR = Draft202012Validator(SCHEMA)
TYPES = SCHEMA["properties"]["events"]["items"]["properties"]["type"]["enum"]


def load_labels(path, role):
    data = json.loads(path.read_text(encoding="utf-8"), parse_float=Decimal)
    VALIDATOR.validate(data)
    if data.get("video_url", data["source"]["video_url"]) != data["source"]["video_url"]:
        raise ValueError(f"{path}: Video bağlantıları tutarsız.")
    first = {}
    for event in data["events"]:
        if event["labeler"] != role:
            raise ValueError(f"{path}: Beklenen etiketleyici {role}.")
        kind = event["type"]
        if kind in data.get("event_visibility", {}):
            raise ValueError(f"{path}: {kind} hem events hem event_visibility içinde.")
        if kind not in first or event["t_start_s"] < first[kind]["t_start_s"]:
            first[kind] = event
    return data, first


def compare(astra, human, tolerance):
    for kind in TYPES:
        a, h = astra.get(kind), human.get(kind)
        row = {"type": kind, "astra": a is not None, "human": h is not None,
               "both": bool(a and h), "delta_ms": None, "delta_frames": None}
        delta = None
        if a and h:
            delta = (Decimal(a["t_start_s"]) - Decimal(h["t_start_s"])) * 1000
            row["delta_ms"] = format(delta.normalize(), "f")
            if a.get("frame_start") is not None and h.get("frame_start") is not None:
                row["delta_frames"] = a["frame_start"] - h["frame_start"]
        if tolerance is not None:
            row["tol_ms"] = tolerance
            row["within_tol"] = abs(delta) <= tolerance if delta is not None else None
        yield row


def display_row(row, columns):
    # Sayısal CSV alanlarını boş tut, durumları konsolda Türkçe göster.
    labels = {"not_observed": "görülmedi", "out_of_view": "kadraj dışı"}
    cells = dict(row)
    reasons = set()
    for role in ("astra", "human"):
        state = row.get(f"{role}_visibility")
        if state:
            cells[role] = labels[state]
            reasons.add(state)
    if reasons:
        reason = "out_of_view" if "out_of_view" in reasons else "not_observed"
        cells["delta_ms"] = cells["delta_frames"] = labels[reason]
    return [str(cells[key]) if cells[key] is not None else "—" for key in columns]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("astra", type=Path)
    parser.add_argument("human", type=Path)
    parser.add_argument("--tol-ms", help="İzin verilen mutlak başlangıç farkı (ms)")
    args = parser.parse_args()
    try:
        tol = Decimal(args.tol_ms) if args.tol_ms is not None else None
        if tol is not None and (not tol.is_finite() or tol < 0):
            parser.error("Tolerans sonlu ve negatif olmayan bir sayı olmalı.")
        a, astra = load_labels(args.astra, "astra")
        h, human = load_labels(args.human, "human")
    except ValidationError as exc:
        parser.error(f"{exc.json_path}: {exc.message}")
    except InvalidOperation:
        parser.error("Geçersiz tolerans.")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    test_id = a["test_id"]
    if not re.fullmatch(r"[\w.-]+", test_id) or test_id != h["test_id"]:
        parser.error("Test kimlikleri farklı veya geçersiz.")
    if a["source"]["video_url"] != h["source"]["video_url"]:
        parser.error("Farklı videolar karşılaştırılamaz.")

    rows = list(compare(astra, human, tol))
    columns = list(rows[0])
    output = Path("data/labels") / f"compare_{test_id}.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    sources = {
        f"{role}_{key}": data["source"][key]
        for role, data in (("astra", a), ("human", h))
        for key in ("license", "attribution")
    }
    visibility = {role: data.get("event_visibility", {})
                  for role, data in (("astra", a), ("human", h))}
    for row in rows:
        row.update(sources)
        if any(visibility.values()):
            for role, states in visibility.items():
                row[f"{role}_visibility"] = states.get(row["type"])
    with output.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    table = [columns] + [display_row(row, columns) for row in rows]
    widths = [max(map(len, col)) for col in zip(*table)]
    for line in table:
        print("  ".join(value.ljust(width) for value, width in zip(line, widths)).rstrip())
    print(output)


if __name__ == "__main__":
    main()

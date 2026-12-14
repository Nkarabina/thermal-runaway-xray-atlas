import csv
import re
from collections import Counter
from decimal import Decimal
from pathlib import Path

import pytest


@pytest.fixture(scope="module")
def manifest():
    path = Path(__file__).resolve().parents[1] / "data" / "manifest.csv"
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        assert reader.fieldnames == [
            "test_id", "cell_type", "cell_model", "chemistry", "trigger_method",
            "video_url", "total_heat_kJ", "mass_loss_g", "ejected_mass_g",
            "source_sheet", "source_row", "video_host", "youtube_id",
        ]
        return list(reader)


def test_coverage(manifest):
    assert len(manifest) == 12
    assert len({r["test_id"] for r in manifest}) == 12
    assert Counter(r["cell_type"] for r in manifest) == {"18650": 4, "21700": 4, "D_cell": 4}
    for cell in ("18650", "21700", "D_cell"):
        methods = {r["trigger_method"] for r in manifest if r["cell_type"] == cell}
        assert methods == {"nail", "heater", "ISC"}


def test_video_links(manifest):
    urls = {r["video_url"] for r in manifest}
    assert len(urls) == 12
    for row in manifest:
        assert row["video_host"] == "youtube"
        assert re.fullmatch(r"[A-Za-z0-9_-]{11}", row["youtube_id"])
        assert row["video_url"] == f"https://youtu.be/{row['youtube_id']}"


def test_sources_and_measurements(manifest):
    assert len({r["source_row"] for r in manifest}) == 12
    for row in manifest:
        assert row["test_id"] and row["cell_model"]
        assert row["source_sheet"] == "Battery Failure Databank"
        assert int(row["source_row"]) >= 2
        assert Decimal(row["total_heat_kJ"]) > 0
        assert 0 <= Decimal(row["ejected_mass_g"]) <= Decimal(row["mass_loss_g"])

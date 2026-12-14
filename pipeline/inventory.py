"""Excel'deki röntgen bağlantılarını yalnızca yerel envantere aktar."""

import csv
from collections import Counter
from urllib.parse import urlsplit

from openpyxl import load_workbook

from .fetch import RAW, source_url, workbook_path

TRIGGERS = {"Nail": "nail", "Heater (Non-ISC)": "heater", "Heater (ISC)": "ISC"}
FORMATS = {"18650": "18650", "21700": "21700", "D-Cell": "D_cell"}
FIELDS = (
    "test_id", "cell_type", "cell_model", "trigger_method", "video_url",
    "source_sheet", "source_row", "source_url", "source.license", "source.attribution",
)


def video_tests(book, url):
    sheet = book["Battery Failure Databank"]
    notice = "\n\n".join(cell.value for cell in book["Disclaimer"]["A"] if cell.value)
    headers = [cell.value for cell in sheet[1]]
    for row in sheet.iter_rows(min_row=2):
        cells = dict(zip(headers, row, strict=True))
        test = cells["Test-ID"]
        if not test.hyperlink:
            continue
        video = test.hyperlink.target
        if test.value == "DLS18_Feb_Run024" and video == "fhttps://youtu.be/KwRJtxPuALk":
            print(f"{test.coordinate} {test.value} atlandı (kaynakta geçersiz URL).")
            continue
        link = urlsplit(video)
        if link.scheme not in {"http", "https"} or link.hostname not in {
            "youtu.be", "www.youtube.com", "youtube.com"
        }:
            raise ValueError(f"Beklenmeyen bağlantı: {test.coordinate}")
        yield (
            test.value, FORMATS[str(cells["Cell-Format"].value)],
            cells["Cell-Description"].value, TRIGGERS[cells["Trigger-Mechanism"].value],
            video, sheet.title, test.row, url, notice,
            "DOE/NREL/ALLIANCE, NASA Battery Failure Databank (STRIVES 20205008725). "
            "Finegan et al., Journal of Power Sources 597, 234106 (2024).",
        )


def main():
    url = source_url()
    book = load_workbook(workbook_path(url), data_only=True)
    try:
        records = list(video_tests(book, url))
    finally:
        book.close()
    output = RAW / "inventory_full.csv"
    with output.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(FIELDS)
        writer.writerows(records)
    print(f"{len(records)} videolu test: {output}")
    for group, count in sorted(Counter((r[1], r[3]) for r in records).items()):
        print(*group, count)


if __name__ == "__main__":
    main()

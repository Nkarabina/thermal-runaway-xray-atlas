"""NLR Battery Failure Databank çalışma kitabını yerel önbelleğe indir."""

import shutil
import tomllib
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from zipfile import ZipFile

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"


def source_url() -> str:
    with Path(__file__).with_name("source.toml").open("rb") as config:
        return tomllib.load(config)["url"]


def workbook_path(url: str) -> Path:
    name = Path(urlsplit(url).path).name
    if not name.lower().endswith(".xlsx"):
        raise ValueError("Kaynak bağlantısı bir .xlsx dosyasını göstermeli.")
    return RAW / name


def fetch() -> Path:
    url = source_url()
    target = workbook_path(url)
    if target.is_file():
        print(f"Zaten mevcut, indirme atlandı: {target.name}")
        return target

    RAW.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=RAW, delete=False) as temp:
        partial = Path(temp.name)
        try:
            request = Request(url, headers={"User-Agent": "XrayAtlas/0.1 (research data downloader)"})
            with urlopen(request, timeout=60) as response:
                shutil.copyfileobj(response, temp)
            temp.flush()
            with ZipFile(partial) as archive:
                archive.getinfo("xl/workbook.xml")
                if archive.testzip() is not None:
                    raise ValueError("Çalışma kitabı bozuk.")
        except BaseException:
            partial.unlink(missing_ok=True)
            raise
    partial.replace(target)
    print(f"İndirildi: {target.name}")
    return target


if __name__ == "__main__":
    fetch()

"""Build an offline atlas from the 2025 DOSM data and a pinned boundary release."""
import argparse
import csv
import json
import sqlite3
from pathlib import Path
from urllib.request import urlretrieve

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
SOURCES = {
    "gdp.csv": "https://storage.dosm.gov.my/gdp/gdp_state_real_supply.csv",
    "population.csv": "https://storage.dosm.gov.my/population/population_state.csv",
    "boundaries.geojson": (
        "https://www.geoboundaries.org/data/snapshots/"
        "1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/"
        "gbOpen/MYS/ADM1/geoBoundaries-MYS-ADM1_simplified.geojson"
    ),
}
ALIASES = {
    "Malacca": "Melaka", "Penang": "Pulau Pinang",
    "Kuala Lumpur": "W.P. Kuala Lumpur", "Labuan": "W.P. Labuan",
    "Putrajaya": "W.P. Putrajaya",
}
SECTORS = ("agriculture", "mining", "manufacturing", "construction", "services")


def rows(filename):
    with (DATA / filename).open(newline="", encoding="utf-8-sig") as source:
        yield from csv.DictReader(source)


def register_metrics(db):
    db.executescript("""
        CREATE TABLE gdp (
            series TEXT, date TEXT, state TEXT, sector TEXT, value REAL,
            PRIMARY KEY (series, date, state, sector)
        );
        CREATE TABLE population (state TEXT PRIMARY KEY, population REAL);
    """)
    db.executemany("INSERT INTO gdp VALUES (:series,:date,:state,:sector,:value)",
                   (row for row in rows("gdp.csv") if row["date"][:4] in ("2024", "2025")))
    db.executemany("INSERT INTO population VALUES (:state,:population)", (
        row for row in rows("population.csv")
        if (row["date"], row["sex"], row["age"], row["ethnicity"])
        == ("2025-01-01", "both", "overall", "overall")
    ))


def map_path(geometry):
    polygons = geometry["coordinates"]
    if geometry["type"] == "Polygon":
        polygons = [polygons]
    if geometry["type"] not in ("Polygon", "MultiPolygon"):
        raise ValueError("Expected polygon boundaries")
    return "".join(
        "M" + "L".join(f"{(lon-98.5)*39:.1f},{(8.5-lat)*39:.1f}" for lon, lat, *_ in ring) + "Z"
        for polygon in polygons for ring in polygon
    )


def build():
    with sqlite3.connect(":memory:") as db:
        db.row_factory = sqlite3.Row
        register_metrics(db)
        records = [dict(row) for row in db.execute((ROOT / "src/metrics.sql").read_text())]
    features = json.loads((DATA / "boundaries.geojson").read_text())["features"]
    geometry = {
        ALIASES.get(f["properties"]["shapeName"], f["properties"]["shapeName"]): f["geometry"]
        for f in features
    }
    records = [row for row in records if row["state"] != "Malaysia"]
    if len(geometry) != 16 or {row["state"] for row in records} != set(geometry):
        raise ValueError("Expected 16 matched DOSM/geoBoundaries regions")
    for row in records:
        if any(value is None for value in row.values()) or min(row["gold"], row["people"]) <= 0:
            raise ValueError(f"Incomplete metrics for {row['state']}")
        row["sectors"] = {sector: row.pop(sector) / (row["gold"] * 10) for sector in SECTORS}
        row["path"] = map_path(geometry[row["state"]])
    template = (ROOT / "src/atlas.html").read_text(encoding="utf-8")
    output = template.replace("__ATLAS_DATA__", json.dumps(records, separators=(",", ":")))
    (ROOT / "index.html").write_text(output, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Redownload raw data")
    args = parser.parse_args()
    DATA.mkdir(exist_ok=True)
    for filename, url in SOURCES.items():
        target = DATA / filename
        if args.refresh or not target.exists():
            temporary = target.with_suffix(".download")
            urlretrieve(url, temporary)
            temporary.replace(target)
    build()

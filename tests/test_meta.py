import re
from pathlib import Path
from urllib.parse import urlsplit
from uuid import UUID

from repository import entries, read_yaml, record, rule_file, samples, schema, strings

ATTACK_ID = re.compile(r"T\d{4}(?:\.\d{3})?", re.ASCII)
REQUIRED_FILES = (
    "query.kql",
    "meta.yml",
    "README.md",
    "samples/positive.json",
    "samples/negative.json",
)
REQUIRED_META = {
    "id",
    "title",
    "attack",
    "tables",
    "licence",
    "log_source_setup",
    "vendor_values",
    "references",
}


def test_metadata(detection_dir: Path) -> None:
    for filename in REQUIRED_FILES:
        assert (detection_dir / filename).is_file(), filename
    meta = read_yaml(detection_dir / "meta.yml")
    assert REQUIRED_META <= meta.keys()
    assert meta["id"] == detection_dir.name.split("-", 1)[0]
    assert isinstance(meta["title"], str) and meta["title"]
    assert isinstance(meta["licence"], str) and meta["licence"]
    tables = strings(meta["tables"])
    assert tables and meta["sigma_table"] in tables
    assert strings(meta["references"])
    setup = record(meta["log_source_setup"])
    assert setup["destination"] == "Log Analytics"
    assert len(strings(setup["categories"])) == len(tables)

    techniques = entries(meta["attack"])
    if not techniques:
        assert isinstance(meta.get("description"), str) and meta["description"]
    for technique in map(record, techniques):
        assert isinstance(technique["id"], str) and ATTACK_ID.fullmatch(technique["id"])
        assert isinstance(technique["name"], str) and technique["name"]

    columns = {column for table in tables for column in schema(table)}
    for vendor in map(record, entries(meta["vendor_values"])):
        assert isinstance(vendor["value"], str) and vendor["value"]
        assert isinstance(vendor["column"], str) and vendor["column"] in columns
        assert isinstance(vendor["source"], str)
        source = urlsplit(vendor["source"])
        assert source.scheme == "https" and source.netloc == "learn.microsoft.com" and source.path


def test_sample_columns(detection_dir: Path) -> None:
    tables = strings(read_yaml(detection_dir / "meta.yml")["tables"])
    columns = {table: schema(table) for table in tables}
    for label in ("positive", "negative"):
        for event in samples(detection_dir, label):
            table = event.get("Type")
            if table is not None:
                assert isinstance(table, str) and table in columns
                assert event.keys() <= columns[table]
            else:
                assert any(event.keys() <= allowed for allowed in columns.values()), event.keys()


def test_detection_ids_and_rule_uuids() -> None:
    folders = sorted((Path(__file__).resolve().parents[1] / "detections").iterdir())
    assert [folder.name.split("-", 1)[0] for folder in folders] == [
        f"ID{number:03}" for number in range(1, 11)
    ]
    ids = []
    for folder in folders:
        rule_id = read_yaml(rule_file(folder))["id"]
        assert isinstance(rule_id, str)
        parsed = UUID(rule_id)
        assert parsed.version == 4 and str(parsed) == rule_id
        ids.append(parsed)
    assert len(set(ids)) == len(ids)

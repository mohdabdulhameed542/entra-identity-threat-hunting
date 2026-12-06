import json
from pathlib import Path
from typing import cast

import yaml

SCHEMAS = Path(__file__).resolve().parent / "schemas"

type Record = dict[str, object]


def record(value: object) -> Record:
    assert isinstance(value, dict) and all(isinstance(key, str) for key in value), value
    return cast(Record, value)


def entries(value: object) -> list[object]:
    assert isinstance(value, list), value
    return cast(list[object], value)


def strings(value: object) -> list[str]:
    items = entries(value)
    assert all(isinstance(item, str) and item for item in items), value
    return cast(list[str], items)


def read_yaml(path: Path) -> Record:
    return record(yaml.safe_load(path.read_text(encoding="utf-8")))


def schema(table: str) -> set[str]:
    path = SCHEMAS / f"{table}.txt"
    assert path.is_file(), f"No schema for {table}"
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    return {line for raw in lines if (line := raw.strip()) and not line.startswith("#")}


def samples(folder: Path, label: str) -> list[Record]:
    data: object = json.loads((folder / "samples" / f"{label}.json").read_text(encoding="utf-8"))
    events = [record(value) for value in entries(data)]
    assert events, f"No {label} events in {folder.name}"
    return events


def rule_file(folder: Path) -> Path:
    """Return the single Sigma rule in a detection folder."""
    rules = sorted(folder.glob("azure_*.yml"))
    if len(rules) != 1:
        raise AssertionError(f"{folder.name}: expected one azure_*.yml rule, found {len(rules)}")
    return rules[0]

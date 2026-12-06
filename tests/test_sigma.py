import json
import re
from fnmatch import fnmatchcase
from pathlib import Path

import pytest
from repository import Record, entries, read_yaml, record, rule_file, samples, schema

MATCH_MODIFIERS = {"contains", "startswith", "endswith", "re"}


def field_parts(key: str) -> tuple[str, str, bool]:
    field, *modifiers = key.split("|")
    assert set(modifiers) <= MATCH_MODIFIERS | {"all"}, key
    matches = MATCH_MODIFIERS.intersection(modifiers)
    assert len(matches) <= 1, key
    return field, next(iter(matches), ""), "all" in modifiers


def value_matches(actual: object, expected: object, modifier: str) -> bool:
    if isinstance(actual, dict | list) and isinstance(expected, str):
        # Dynamic audit payloads are matched as compact JSON.
        actual = json.dumps(actual, ensure_ascii=False, separators=(",", ":"))
    if not isinstance(actual, str) or not isinstance(expected, str):
        return not modifier and type(actual) is type(expected) and actual == expected
    if modifier == "re":
        return re.search(expected, actual) is not None
    actual, expected = actual.casefold(), expected.casefold()
    if modifier == "contains":
        return expected in actual
    if modifier == "startswith":
        return actual.startswith(expected)
    if modifier == "endswith":
        return actual.endswith(expected)
    return actual == expected


def field_matches(event: Record, key: str, expected: object) -> bool:
    field, modifier, match_all = field_parts(key)
    values = entries(expected) if isinstance(expected, list) else [expected]
    assert values, key
    results = (value_matches(event.get(field), value, modifier) for value in values)
    return all(results) if match_all else any(results)


def selection_matches(selection: object, event: Record) -> bool:
    maps = entries(selection) if isinstance(selection, list) else [selection]
    return any(
        all(field_matches(event, key, value) for key, value in record(fields).items())
        for fields in maps
    )


class Condition:
    """Evaluate the rule condition with Sigma's not, and, or precedence."""

    def __init__(self, expression: str, selections: dict[str, bool]) -> None:
        self.tokens = iter(expression.replace("(", " ( ").replace(")", " ) ").split())
        self.current = next(self.tokens, None)
        self.selections = selections

    def accept(self, token: str) -> bool:
        if self.current != token:
            return False
        self.current = next(self.tokens, None)
        return True

    def evaluate(self) -> bool:
        matched = self.parse_or()
        assert self.current is None, f"Unexpected token {self.current!r}"
        return matched

    def parse_or(self) -> bool:
        matched = self.parse_and()
        while self.accept("or"):
            other = self.parse_and()
            matched = matched or other
        return matched

    def parse_and(self) -> bool:
        matched = self.parse_term()
        while self.accept("and"):
            other = self.parse_term()
            matched = matched and other
        return matched

    def parse_term(self) -> bool:
        if self.accept("not"):
            return not self.parse_term()
        if self.accept("("):
            matched = self.parse_or()
            assert self.accept(")"), "Missing closing parenthesis"
            return matched

        token = self.current
        assert token is not None, "Missing selection"
        self.accept(token)
        if token in {"1", "all"}:
            assert self.accept("of") and self.current is not None, "Missing selection pattern"
            pattern = self.current
            self.accept(pattern)
            selected = [
                matched
                for name, matched in self.selections.items()
                if pattern == "them" or fnmatchcase(name, pattern)
            ]
            assert selected, f"No selections match {pattern!r}"
            return any(selected) if token == "1" else all(selected)
        assert token in self.selections, f"Unknown selection {token!r}"
        return self.selections[token]


def matches(detection: Record, event: Record) -> bool:
    condition = detection["condition"]
    assert isinstance(condition, str)
    selections = {
        key: selection_matches(value, event)
        for key, value in detection.items()
        if key != "condition"
    }
    return Condition(condition, selections).evaluate()


def test_sigma_rule(detection_dir: Path) -> None:
    table = read_yaml(detection_dir / "meta.yml")["sigma_table"]
    assert isinstance(table, str)
    allowed = schema(table)
    rule = read_yaml(rule_file(detection_dir))
    detection = record(rule["detection"])
    assert record(rule["logsource"])["product"] == "azure"
    assert rule["status"] == "experimental"
    for name, selection in detection.items():
        if name == "condition":
            continue
        field_maps = entries(selection) if isinstance(selection, list) else [selection]
        assert field_maps, name
        for fields in map(record, field_maps):
            assert fields, name
            assert {field_parts(key)[0] for key in fields} <= allowed, fields.keys()
    assert any(matches(detection, event) for event in samples(detection_dir, "positive"))
    for event in samples(detection_dir, "negative"):
        assert not matches(detection, event), event


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("selection_a or selection_b and not selection_a", True),
        ("not (selection_a or selection_b)", False),
        ("1 of selection_* and not selection_b", True),
        ("all of selection_*", False),
        ("all of them", False),
    ],
)
def test_condition_precedence(expression: str, expected: bool) -> None:
    selections = {"selection_a": True, "selection_b": False}
    assert Condition(expression, selections).evaluate() is expected


@pytest.mark.parametrize(
    ("key", "expected_value", "expected"),
    [
        ("ActivityDisplayName", ["add", "update app"], True),
        ("ActivityDisplayName|contains|all", ["Update", "app"], True),
        ("ActivityDisplayName|contains|all", ["Update", "user"], False),
        ("ActivityDisplayName|startswith", "up", True),
        ("ActivityDisplayName|endswith", "App", True),
        ("ActivityDisplayName|re", r"^Update\s\w+$", True),
    ],
)
def test_field_modifiers(key: str, expected_value: object, expected: bool) -> None:
    assert field_matches({"ActivityDisplayName": "Update app"}, key, expected_value) is expected

import re
from pathlib import Path

import pytest
from repository import SCHEMAS, read_yaml, schema, strings

KEYWORDS = set(
    """
    let union where project extend summarize by join on kind inner leftouter leftanti
    distinct order sort asc desc mv-expand mv-apply to typeof string bool long datetime
    and or in in~ true false null between matches regex has contains startswith endswith
""".split()
)
FUNCTIONS = set(
    """
    ago arg_min array_concat array_length bin case coalesce count countif datetime_part
    datetime_utc_to_local dayofweek dynamic extract extract_all iff isempty isnotempty
    isnull make_set make_set_if materialize max min not
    pack_array parse_json replace_regex set_difference set_intersect split strcmp
    strlen take_any take_anyif tobool tolong tolower tostring toupper
""".split()
)
IGNORED = re.compile(r"""@"(?:""|[^"])*"|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|//[^\r\n]*""")
IDENTIFIER = r"[A-Za-z_]\w*"
ASSIGNMENT = re.compile(rf"\b({IDENTIFIER})\s*=(?!=|~)")
TOKEN = re.compile(rf"\b(?:mv-expand|mv-apply)\b|\b\d+(?:\.\d+)?(?:[a-z]+)?\b|{IDENTIFIER}|\.")


def column_candidates(query: str) -> set[str]:
    """Scan every expression for bare names after removing strings and comments.

    Single equals declares aliases or query options in these queries. Dynamic member
    names after a dot are payload keys. Remove join-side qualifiers so their columns
    remain visible. This lexical check does not infer column types or operator scope.
    """
    code = IGNORED.sub(" ", query)
    code = re.sub(r"\$(?:left|right)\s*\.\s*", "", code)
    aliases = set(ASSIGNMENT.findall(code))
    tokens = TOKEN.findall(code)
    identifiers = {
        token
        for index, token in enumerate(tokens)
        if re.fullmatch(IDENTIFIER, token) and (index == 0 or tokens[index - 1] != ".")
    }
    return identifiers - aliases - KEYWORDS - FUNCTIONS


def test_query_columns(detection_dir: Path) -> None:
    meta = read_yaml(detection_dir / "meta.yml")
    tables = set(strings(meta["tables"]))
    columns = {column for table in tables for column in schema(table)}
    known_tables = {path.stem for path in SCHEMAS.glob("*.txt")}
    query = (detection_dir / "query.kql").read_text(encoding="utf-8")
    candidates = column_candidates(query)
    assert candidates & known_tables == tables, "Query tables differ from metadata"
    assert not (unknown := candidates - columns - tables), f"Unknown KQL names: {sorted(unknown)}"


@pytest.mark.parametrize(
    "pipeline",
    [
        "| where Misspelled == 0",
        "| project Name = Misspelled",
        "| extend Name = tostring(Misspelled)",
        "| summarize Total = count() by Misspelled",
        "| join kind=inner (SigninLogs) on $left.UserId == $right.Misspelled",
        "| where Status.errorCode != Misspelled",
    ],
)
def test_column_extractor_finds_unknown_input(pipeline: str) -> None:
    assert "Misspelled" in column_candidates(f"SigninLogs\n{pipeline}")

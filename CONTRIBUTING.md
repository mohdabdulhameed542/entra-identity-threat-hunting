# Contributing

Use Python 3.12 and run the same checks as CI from the repository root.

```sh
python -m pip install -r requirements-dev.txt
ruff check .
ruff format --check .
mypy --strict
pytest
sigma check --file-pattern "azure_*.yml" --fail-on-issues --exclude number_as_string detections/
```

Each detection folder holds one Sigma rule named `azure_<id>_<slug>.yml`. The MFA rule keeps result codes as strings to match the Entra sign-in schema.

Keep pull requests focused. For a detection change, update the query, Sigma rule, metadata, and samples as needed. Cite Microsoft Learn for event values and check columns against `tests/schemas`. Describe the behavior change, expected false positives, and which checks ran. Use synthetic events in fixtures and examples.

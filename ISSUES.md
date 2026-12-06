# Draft issues

## Document a VPN egress tuning example

Labels `good first issue`, `documentation`

Add an ID001 tuning example for sanctioned VPN egress that uses documentation IP addresses.

Acceptance criteria

- Show where the filter belongs and how it affects both sides of the comparison.
- Explain how to retain matches for unexpected networks.

## Add Graph URI boundary samples

Labels `good first issue`, `tests`

Extend ID010 samples for valid collection requests and similar-looking single-resource paths.

Acceptance criteria

- Cover a relative beta collection path and a directory role member endpoint.
- Verify that only the collection event matches Sigma.

## Record the required baseline history

Labels `good first issue`, `documentation`

Document how much searchable data the baseline-based hunts need with their default parameters.

Acceptance criteria

- Cover ID002, ID006, and ID009 and include the default hunt window in the total.
- Explain how missing days of history affect interpretation.

## Add consent scope lookalike samples

Labels `good first issue`, `tests`

Add ID005 negative samples with scopes that share a prefix with higher-risk scopes.

Acceptance criteria

- Include `Mail.ReadBasic` and `Mail.ReadWrite.Shared`.
- Keep a matching exact-scope event and run the Sigma fixture checks.

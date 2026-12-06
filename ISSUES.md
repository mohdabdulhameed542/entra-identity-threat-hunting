# Good first issues

## Document a VPN egress tuning example for ID001

Label: `documentation`

Add a tuning section to the ID001 README that excludes sanctioned VPN egress, using documentation IP ranges. It should show where the filter goes and how to keep matches for unexpected networks.

## Add Graph URI boundary samples for ID010

Labels: `tests`, `good first issue`

Valid collection requests and look-alike single-resource paths need sample coverage.

- A relative beta collection path and a directory role member endpoint.
- Only the collection event matches the Sigma rule.

## Record the history the baseline hunts need

Label: `documentation`

ID002, ID004, ID006, ID007 and ID009 state how many days of history they need. The other hunts do not say how much searchable data their default lookback requires or what shorter retention does to their results; add that to each of their READMEs.

## Add consent scope look-alike samples for ID005

Labels: `tests`, `good first issue`

Add negative samples whose scopes share a prefix with risky ones, namely `Mail.ReadBasic` and `Mail.ReadWrite.Shared`. Keep an exact-scope positive and confirm the Sigma fixture test still passes.

# ID006 Application credential followed by sign-in from a new IP

Finds credential additions followed by a successful service principal sign-in from an IP absent before the change. Added credentials can give persistent application access.

## Quickstart

Stream the categories in [meta.yml](meta.yml) to Log Analytics. Paste [query.kql](query.kql) into the workspace or Microsoft Sentinel Logs. Set the time picker to cover the lookback and any baseline.

## Tuning

Set `ip_baseline` to cover deployment cycles and `followup_window` for expected sign-in delay. Check the credential key ID and audit change.

## Limitations

Sigma matches the audit operation, including application edits that may remove credentials. KQL checks the added-key delta for application edits and links on a service principal object ID, application client ID, or newly added credential key ID. A match on the object or client ID alone does not identify the credential used.

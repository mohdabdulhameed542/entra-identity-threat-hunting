# ID005 Risky OAuth consent

Finds user-context consent for sensitive delegated scopes and admin consent for all principals. A grant can give an app ongoing access to user data.

## Quickstart

Stream the categories in [meta.yml](meta.yml) to Log Analytics. Paste [query.kql](query.kql) into the workspace or Microsoft Sentinel Logs. Set the time picker to cover the lookback and any baseline.

## Tuning

Set `known_admin_ids` to lowercase Entra object IDs and review `risky_scopes` for the tenant. Inspect the app publisher and permission grant.

## Limitations

The audit flag describes the consent operation. It does not establish the actor's directory roles, so maintain the admin list for role-based exclusions. Sigma matches the grant text and does not evaluate the admin list or audit flag.

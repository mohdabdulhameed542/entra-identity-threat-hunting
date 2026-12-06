# ID005 Risky OAuth consent

The hunt flags user-context consent for sensitive delegated scopes and admin consent for all principals. A grant can give an app ongoing access to user data and can precede token theft. Consent alone does not show token theft. [Related technique T1528](https://attack.mitre.org/techniques/T1528/)

## Quickstart

Start with the past day of `AuditLogs` in [query.kql](query.kql). Inspect the app publisher and permissions on any matching grant.

## Tuning

Review `risky_scopes` for the tenant and populate `known_admin_ids` with lowercase Entra object IDs.

## Limitations

The audit flag describes the consent operation. The KQL uses the admin list for exclusions based on actor identity. Sigma matches the grant text alone.

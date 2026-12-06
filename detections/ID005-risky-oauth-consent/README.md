# ID005 Risky OAuth consent

The hunt flags user-context consent that adds a risky delegated scope and admin consent whose new grant applies to all principals. A grant can give an app ongoing access to user data and can precede token theft. Consent alone does not show token theft. [Related technique T1528](https://attack.mitre.org/techniques/T1528/)

## Quickstart

Start with the past day of `AuditLogs` in [query.kql](query.kql). Inspect the app publisher and permissions on any matching grant.

## Tuning

Review `risky_scopes` for the tenant and populate `known_admin_ids` with lowercase Entra object IDs.

## Limitations

The audit flag describes the consent operation. The KQL uses the admin list for exclusions based on actor identity. Sigma flags consent events whose modified properties mention a risky scope or `AllPrincipals`, in either the old or new value. The [KQL query](query.kql) is the precise check: for user-context consent it reports only risky scopes absent from the old grant, and administrator consent for all principals matches whether or not the grant adds a risky scope.

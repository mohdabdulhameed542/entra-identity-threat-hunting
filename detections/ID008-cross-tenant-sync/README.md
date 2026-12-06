# ID008 Unapproved cross-tenant access and sync changes

This hunt is relevant only where cross-tenant sync is configured. It flags changes to partner or default access settings and newly enabled inbound sync by actors outside the allowlist.

## Quickstart

Run [query.kql](query.kql) against the workspace's `AuditLogs`. The default lookback is one day.

## Tuning

Use lowercase Entra object IDs for authorized users and service principals in `approved_actor_ids`. Include application client IDs where the logs carry only those identifiers.

## Limitations

KQL compares the old and new inbound flags and includes changes with missing actor IDs. Sigma matches sync operations in either direction, including updates that disable sync.

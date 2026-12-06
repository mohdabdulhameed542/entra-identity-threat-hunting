# ID008 Unapproved cross-tenant access and sync changes

Changes to partner or default cross-tenant access settings are flagged in any tenant that uses B2B collaboration or B2B direct connect, including domain-based partner entries and resets of the default setting. The inbound sync branch only applies where cross-tenant synchronization is configured. Both branches skip actors on the allowlist.

## Running it

Run [query.kql](query.kql) against the workspace's `AuditLogs`. The default lookback is one day.

## Tuning

Use lowercase Entra object IDs for authorized users and service principals in `approved_actor_ids`. Include application client IDs where the logs carry only those identifiers.

## Limitations

The KQL compares the old and new inbound flags and includes changes with missing actor IDs. Sigma matches sync operations in either direction, including updates that disable sync.

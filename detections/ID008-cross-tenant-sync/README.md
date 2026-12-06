# ID008 Unapproved cross-tenant access and sync changes

Finds partner and cross-tenant access changes or newly enabled inbound sync by an unapproved actor. These changes can permit external identities to enter the tenant.

## Quickstart

Stream the categories in [meta.yml](meta.yml) to Log Analytics. Paste [query.kql](query.kql) into the workspace or Microsoft Sentinel Logs. Set the time picker to cover the lookback and any baseline.

## Tuning

Set `approved_actor_ids` to lowercase Entra object IDs for authorized users and service principals, or application client IDs where only those are logged.

## Limitations

Sigma matches the operation, including sync updates that disable sync. The query inspects the old and new inbound flag and returns changes with missing actor IDs for review.

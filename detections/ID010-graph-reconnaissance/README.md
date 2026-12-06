# ID010 Microsoft Graph directory enumeration burst

Finds bursts of distinct Microsoft Graph list requests for users, groups, service principals or directory roles. Enumeration can map accounts, role assignments and application identities.

## Quickstart

Stream the categories in [meta.yml](meta.yml) to Log Analytics. Paste [query.kql](query.kql) into the workspace or Microsoft Sentinel Logs. Set the time picker to cover the lookback and any baseline.

## Tuning

Set `burst_window` and `minimum_requests` from ordinary traffic. Review the caller and source IPs. Delegated requests group by user and app-only requests by service identity.

## Limitations

Sigma matches one request. Fixed KQL windows can split a burst at a boundary. The query covers the four listed collections and counts attempted requests regardless of response status.

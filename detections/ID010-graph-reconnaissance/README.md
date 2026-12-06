# ID010 Microsoft Graph directory enumeration burst

The query counts distinct Microsoft Graph list requests for users, groups, service principals, and directory roles within five-minute windows by default.

## Quickstart

Enable `MicrosoftGraphActivityLogs` export, then run [query.kql](query.kql) over a representative day of Graph activity.

## Tuning

Review the caller and source IPs before tuning `burst_window` and `minimum_requests`. The query groups delegated requests by user and app-only requests by service identity.

## What it misses

Fixed KQL windows can split a burst at a boundary. The query counts attempts regardless of response status. Sigma matches a single request. The query counts requests in fixed bins of `burst_window` with `bin(TimeGenerated, burst_window)`, so a burst that crosses a bin boundary is split across two bins and can fall below the threshold in both; lower the threshold or use a sliding window if that matters.

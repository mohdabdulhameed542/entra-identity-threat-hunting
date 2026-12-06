# ID006 Application credential followed by sign-in from a new IP

The hunt links credential additions to successful service principal sign-ins from IPs absent before the change. When both logs contain key IDs, the sign-in key ID must match an added key. If either side lacks a key ID, the hunt links the logs by service principal or application ID within the follow-up window. Each change, service principal, and IP combination returns the earliest qualifying sign-in.

## Where to run

Export `AuditLogs` and `ServicePrincipalSignInLogs` to one workspace. The defaults in [query.kql](query.kql) use 16 days of sign-in history, including the two-day change lookback and 14-day IP baseline.

## Tuning

The `ip_baseline` should cover a typical deployment cycle. Adjust `followup_window` for the expected delay between an addition and the first sign-in.

## Limitations

Sigma matches the audit operation, including application edits that may remove credentials. KQL checks the added-key delta for application edits. Rows with `CredentialKeyMatch` set to `false` show a time-window association only.

## Sample results

The [positive](samples/positive.json) and [negative](samples/negative.json) events form one input set. Use `datetime(2026-12-05)` as `hunt_start` with these samples. The [expected rows](samples/expected.json) include the 08:40 UTC sign-in from `203.0.113.20` once. The 08:39 sign-in from that IP uses a different key, and the 08:50 sign-in repeats the qualifying key. The two other rows cover a missing audit key ID and a missing sign-in key ID.

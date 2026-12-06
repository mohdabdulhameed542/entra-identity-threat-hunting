# ID004 MFA failures followed by success

Finds repeated failed MFA challenges in the hour before a successful interactive sign-in. The sequence can indicate that a user accepted a prompt after repeated attempts.

## Quickstart

Stream the categories in [meta.yml](meta.yml) to Log Analytics. Paste [query.kql](query.kql) into the workspace or Microsoft Sentinel Logs. Set the time picker to cover the lookback and any baseline.

## Tuning

Set `minimum_failures` and `failure_window` for local retry patterns. Compare the failure and success IPs during triage.

## Limitations

Sigma matches one failed challenge. KQL counts failures and requires a subsequent success. The codes cover incomplete MFA and can include errors without a delivered push.

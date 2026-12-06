# ID004 MFA failures followed by success

By default, a successful interactive sign-in qualifies after at least five incomplete MFA attempts for the same user within the preceding hour.

## Quickstart

Run [query.kql](query.kql) against `SigninLogs`. Give the default query one day and one hour of history so it can count failures before the start of the lookback.

## Tuning

Compare the failure and success IPs during triage. Tune `minimum_failures` and `failure_window` for local retry patterns.

## Limitations

The result codes cover incomplete MFA and can include errors without a delivered push. Sigma matches a single incomplete attempt.

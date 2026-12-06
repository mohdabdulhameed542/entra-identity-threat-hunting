# ID004 MFA failures followed by success

By default, a successful interactive sign-in qualifies after at least five attempts with result code 500121 for the same user within the preceding hour.

## Quickstart

Run [query.kql](query.kql) against `SigninLogs`. Give the default query one day and one hour of history so it can count failures before the start of the lookback.

## Tuning

Compare the failure and success IPs during triage. Tune `minimum_failures` and `failure_window` for local retry patterns.

## Limitations

Result code 500121 means the user did not complete the MFA prompt, so it can also appear when no push was delivered. Sigma matches a single incomplete attempt.

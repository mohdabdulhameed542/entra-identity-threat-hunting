# ID002 Device code phishing

Device code phishing can cause a victim to authorize a session the attacker controls. The query flags device code sign-ins by users with no activity on that flow in the preceding 14-day baseline.

## Quickstart

With `SigninLogs` populated, give [query.kql](query.kql) 15 days of history for the default one-day lookback and 14-day baseline.

## Adjusting

To focus on users absent from the baseline, set `only_new_users` to `true`. Compare matching applications and devices with approved use.

## Limitations

Sigma matches the flow in one event. It has no historical baseline. The query includes failed sign-ins and sessions originally initiated by device code.

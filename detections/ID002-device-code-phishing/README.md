# ID002 Device code phishing

Finds device code sign-ins and flags users with no device code activity in the preceding 14-day baseline. Device code phishing can cause a victim to authorize a session the attacker controls.

## Quickstart

Stream the categories in [meta.yml](meta.yml) to Log Analytics. Paste [query.kql](query.kql) into the workspace or Microsoft Sentinel Logs. Set the time picker to cover the lookback and any baseline.

## Tuning

Set `only_new_users` to `true` to return only users absent from the baseline. Compare matching applications and devices with approved use.

## Limitations

Sigma matches the flow in one event. It has no historical baseline. The query includes failed sign-ins and sessions originally initiated by device code.

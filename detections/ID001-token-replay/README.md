# ID001 Token replay across countries or ASNs

Finds successful sign-ins that reuse one user session across countries or ASNs in 15 minutes. A stolen token can let an attacker reuse an authenticated session.

## Quickstart

Stream the categories in [meta.yml](meta.yml) to Log Analytics. Paste [query.kql](query.kql) into the workspace or Microsoft Sentinel Logs. Set the time picker to cover the lookback and any baseline.

## Tuning

Set `lookback` and `replay_window` for your sign-in volume. Check VPN and mobile egress before escalating.

## Limitations

Sigma matches the anomalous-token sign-in indicator, which requires Entra ID P2. KQL compares session pairs independently of Identity Protection. The comparison requires a country or ASN value on both sign-ins.

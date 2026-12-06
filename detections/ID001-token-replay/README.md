# ID001 Token replay across countries or ASNs

The hunt pairs successful sign-ins that share a user session and occur within 15 minutes of each other. A change in country or ASN qualifies the pair.

## Running it

Send interactive and non-interactive sign-ins to the same Log Analytics workspace. Run [query.kql](query.kql) over the lookback plus the replay window.

## Tuning

Check VPN and mobile egress before escalating. Adjust `lookback` and `replay_window` for your sign-in volume.

## Limitations

Sigma matches the anomalous-token sign-in indicator, which requires Entra ID P2. KQL compares session pairs independently of Identity Protection. The comparison requires a country or ASN value on both sign-ins.

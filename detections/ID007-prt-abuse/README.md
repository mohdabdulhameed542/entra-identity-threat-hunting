# ID007 Primary refresh token access attempt

Surfaces Identity Protection reports of possible access to a primary refresh token. A stolen PRT can put the user's single sign-on session at risk.

## Quickstart

Stream the categories in [meta.yml](meta.yml) to Log Analytics. Paste [query.kql](query.kql) into the workspace or Microsoft Sentinel Logs. Set the time picker to cover the lookback and any baseline.

## Tuning

Set `lookback` to cover investigation and offline detection delays. Review available device telemetry in Defender for Endpoint.

## Limitations

Sigma and KQL use the same risk type. The risk event indicates a possible attempt and does not establish token extraction or successful replay.

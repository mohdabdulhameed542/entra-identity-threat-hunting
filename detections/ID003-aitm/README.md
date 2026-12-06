# ID003 AiTM sign-in and session reuse

Finds a successful interactive sign-in followed by session reuse from another IP or ASN and a related Identity Protection risk event. A reverse proxy can capture and replay session material.

## Quickstart

Stream the categories in [meta.yml](meta.yml) to Log Analytics. Paste [query.kql](query.kql) into the workspace or Microsoft Sentinel Logs. Set the time picker to cover the lookback and any baseline.

## Tuning

Set `replay_window` for expected network transitions. Increase `lookback` when investigating offline risk detections.

## Limitations

Sigma matches one user-risk event. The query requires the risk event to share a user and correlation ID with either sign-in, so risks without a usable correlation ID are skipped.

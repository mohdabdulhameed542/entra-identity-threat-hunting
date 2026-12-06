# ID003 AiTM sign-in and session reuse

A reverse proxy can capture session material for replay. This hunt pairs a successful interactive sign-in with later use of the same session from another IP or ASN and a related Identity Protection risk event.

## Quickstart

Export both sign-in categories and `UserRiskEvents` to one workspace before running [query.kql](query.kql). Include the replay window in addition to the lookback.

## Tuning

Offline risk detections can arrive late, so increase `lookback` when investigating them. Adjust `replay_window` for expected network transitions.

## Limitations

The KQL join requires a matching user and correlation ID on a risk event and either sign-in. Sigma matches the risk event on its own.

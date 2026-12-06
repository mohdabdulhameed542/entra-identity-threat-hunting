# ID007 Primary refresh token access attempt

Identity Protection reports possible primary refresh token access under the `attemptedPrtAccess` risk type. A stolen PRT can put the user's single sign-on session at risk.

## Quickstart

The [query](query.kql) reads seven days of `AADUserRiskEvents` by default. Export `UserRiskEvents` to the workspace to populate that table.

## Triage and tuning

Allow for offline detection delays in `lookback`. Review available device telemetry in Defender for Endpoint alongside the risk event.

## Limitations

Both rules use the same risk type, which describes a possible access attempt. Token extraction and replay require separate evidence.

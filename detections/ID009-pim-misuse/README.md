# ID009 Unusual PIM activation or permanent assignment outside PIM

The activation branch flags highly privileged roles activated after hours or by people with few prior activations. The other branch finds explicit permanent directory role assignments outside PIM, which can leave persistent administrative access.

## Quickstart

The default [query](query.kql) needs 31 days of `AuditLogs` history for the one-day lookback and 30-day activation baseline.

## Tuning

Use the tenant's timezone and business hours. Adjust `privileged_roles` and `rare_activation_max` for local role and activation patterns, and retain enough history for `baseline_window`.

## Limitations

The permanent-assignment branch depends on the explicit operation name, and activation coverage depends on the role name in audit targets. Sigma looks for one role event at a time.

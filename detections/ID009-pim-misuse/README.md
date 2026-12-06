# ID009 Unusual PIM activation or permanent assignment outside PIM

Finds highly privileged role activations outside business hours or by rare activators. It also finds explicit permanent directory role assignments outside PIM, which can leave persistent administrative access.

## Quickstart

Stream the categories in [meta.yml](meta.yml) to Log Analytics. Paste [query.kql](query.kql) into the workspace or Microsoft Sentinel Logs. Set the time picker to cover the lookback and any baseline.

## Tuning

Set `business_timezone`, business hours, `privileged_roles`, and `rare_activation_max` for the tenant. Keep enough history for `baseline_window`.

## Limitations

Sigma looks for one role event and has no time or frequency context. The permanent-assignment branch depends on the explicit operation name. Activation coverage depends on the role name in audit targets.

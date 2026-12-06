# entra-identity-threat-hunting

KQL hunts and Sigma rules for identity attacks in Microsoft Entra logs, covering token replay, device code phishing, AiTM, MFA fatigue, risky OAuth consent, application credential abuse, PRT access attempts, cross-tenant sync changes, PIM misuse and Graph reconnaissance. Each detection lists its log sources and licence and includes synthetic positive and negative events. Local tests check KQL column names against the saved table schemas.

## Quickstart

1. Create a Python 3.12 environment and install the development dependencies. On PowerShell, activate the environment with `./.venv/Scripts/Activate.ps1`.

   ```sh
   python -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements-dev.txt
   pytest
   ```

2. Stream the categories listed for a detection to your Log Analytics workspace. In Log Analytics or Microsoft Sentinel Logs, paste that detection's `query.kql` and run it. Set the time picker to include the query lookback, correlation window, and baseline.

## Requirements and permissions

Local checks need Python 3.12 and the pinned packages. Running a hunt needs a real Microsoft Entra tenant, an Azure subscription, and a Log Analytics workspace that receives the required categories. Microsoft Sentinel is optional.

Use the Microsoft Entra **Security Administrator** role to configure diagnostic settings. Use **Log Analytics Reader** on the destination workspace to run the queries. The Entra admin center's Log Analytics entry point also requires **Reports Reader** in the tenant. For access through Microsoft Sentinel, use **Microsoft Sentinel Reader** on the Sentinel workspace resource group and the workspace log permissions. [Entra log integration](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/howto-integrate-activity-logs-with-azure-monitor-logs) · [Log Analytics permissions](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/howto-analyze-activity-logs-log-analytics) · [Sentinel roles](https://learn.microsoft.com/en-us/azure/sentinel/roles)

All hunts require diagnostic export to Log Analytics. Entra ID P1 covers most hunts. The Identity Protection and PIM based ones need higher licences, listed in the last column.

| Detection | ATT&CK | Tables | Licence |
| --- | --- | --- | --- |
| [ID001 Token replay across countries or ASNs](detections/ID001-token-replay/README.md) | T1550.001, related to T1528 | `SigninLogs`, `AADNonInteractiveUserSignInLogs` | P1 for KQL, P2 for Sigma |
| [ID002 Device code phishing](detections/ID002-device-code-phishing/README.md) | T1566.002, T1528 | `SigninLogs` | P1 |
| [ID003 AiTM sign-in and session reuse](detections/ID003-aitm/README.md) | T1557, T1550.001 | `SigninLogs`, `AADNonInteractiveUserSignInLogs`, `AADUserRiskEvents` | P2; AiTM risk detection needs Microsoft 365 E5 with EMS E5 |
| [ID004 MFA failures followed by success](detections/ID004-mfa-fatigue/README.md) | T1621 | `SigninLogs` | P1 |
| [ID005 Risky OAuth consent](detections/ID005-risky-oauth-consent/README.md) | Related to T1528 | `AuditLogs` | P1 |
| [ID006 Application credential followed by sign-in from a new IP](detections/ID006-application-credential/README.md) | T1098.001 | `AuditLogs`, `AADServicePrincipalSignInLogs` | P1 |
| [ID007 Primary refresh token access attempt](detections/ID007-prt-abuse/README.md) | T1528 | `AADUserRiskEvents` | P2 with Defender for Cloud Apps, or Microsoft 365 E5 with EMS E5; signal from Defender for Endpoint |
| [ID008 Unapproved cross-tenant access and sync changes](detections/ID008-cross-tenant-sync/README.md) | T1136.003, T1484.002 | `AuditLogs` | P1. Access-setting branch applies wherever B2B is used; the sync branch needs cross-tenant synchronization, whose licensing varies by scenario |
| [ID009 Unusual privileged role activation or permanent assignment](detections/ID009-pim-misuse/README.md) | T1098.003 | `AuditLogs` | P2 or ID Governance for PIM |
| [ID010 Microsoft Graph directory enumeration burst](detections/ID010-graph-reconnaissance/README.md) | T1087.004, T1069.003, T1526 | `MicrosoftGraphActivityLogs` | P1 |

### Log source setup

In the Microsoft Entra admin center, open **Entra ID > Monitoring & health > Diagnostic settings**. Add or edit a setting, select the categories below, and choose **Send to Log Analytics workspace**. Use the same workspace for tables joined by a hunt. [Microsoft Learn setup guide](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/howto-integrate-activity-logs-with-azure-monitor-logs) · [Diagnostic categories](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-diagnostic-settings-logs-options)

| Diagnostic setting category | Workspace table |
| --- | --- |
| `SignInLogs` | `SigninLogs` |
| `NonInteractiveUserSignInLogs` | `AADNonInteractiveUserSignInLogs` |
| `AuditLogs` | `AuditLogs` |
| `ServicePrincipalSignInLogs` | `AADServicePrincipalSignInLogs` |
| `UserRiskEvents` | `AADUserRiskEvents` |
| `MicrosoftGraphActivityLogs` | `MicrosoftGraphActivityLogs` |

## Design

Each detection folder contains a KQL hunt, a single-event Sigma rule, metadata with source links, and synthetic positive and negative samples. The KQL `let` statements set time windows, baselines, and thresholds. Metadata records Microsoft event values and the Sigma input table. The [ATT&CK coverage map](docs/attack-coverage.md) describes the observed behaviors.

Sigma uses the Azure `signinlogs`, `auditlogs`, and `riskdetection` services. The Graph rule uses `microsoftgraphactivitylogs`. Configure the backend to route that service to the Graph activity stream and preserve fields from the listed input table. [Sigma log sources](https://sigmahq.io/docs/basics/log-sources.html) · [SigmaHQ Azure Identity Protection example](https://github.com/SigmaHQ/sigma/blob/master/rules/cloud/azure/identity_protection/azure_identity_protection_anomalous_user.yml)

## Limitations

Local tests cover table schemas and single-event Sigma matches on synthetic data. The KQL has not been run against a live workspace. Tune thresholds, allowlists, and hours for your tenant. Missing telemetry, short retention, and late risk events can reduce coverage.

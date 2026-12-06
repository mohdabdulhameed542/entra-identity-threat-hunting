# ATT&CK coverage

| Detection | Enterprise ATT&CK techniques |
| --- | --- |
| [ID001](../detections/ID001-token-replay/README.md) Token replay across countries or ASNs | [T1550.001 Application Access Token](https://attack.mitre.org/techniques/T1550/001/), [T1528 Steal Application Access Token](https://attack.mitre.org/techniques/T1528/) |
| [ID002](../detections/ID002-device-code-phishing/README.md) Device code phishing | [T1566.002 Spearphishing Link](https://attack.mitre.org/techniques/T1566/002/), [T1528 Steal Application Access Token](https://attack.mitre.org/techniques/T1528/) |
| [ID003](../detections/ID003-aitm/README.md) AiTM sign-in and session reuse | [T1557 Adversary-in-the-Middle](https://attack.mitre.org/techniques/T1557/), [T1550.001 Application Access Token](https://attack.mitre.org/techniques/T1550/001/) |
| [ID004](../detections/ID004-mfa-fatigue/README.md) MFA failures followed by success | [T1621 Multi-Factor Authentication Request Generation](https://attack.mitre.org/techniques/T1621/) |
| [ID005](../detections/ID005-risky-oauth-consent/README.md) Risky OAuth consent | — |
| [ID006](../detections/ID006-application-credential/README.md) Application credential followed by sign-in from a new IP | [T1098.001 Additional Cloud Credentials](https://attack.mitre.org/techniques/T1098/001/) |
| [ID007](../detections/ID007-prt-abuse/README.md) Primary refresh token access attempt | [T1528 Steal Application Access Token](https://attack.mitre.org/techniques/T1528/) |
| [ID008](../detections/ID008-cross-tenant-sync/README.md) Unapproved cross-tenant access and sync changes | [T1136.003 Cloud Account](https://attack.mitre.org/techniques/T1136/003/), [T1484.002 Trust Modification](https://attack.mitre.org/techniques/T1484/002/) |
| [ID009](../detections/ID009-pim-misuse/README.md) Unusual PIM activation or permanent assignment outside PIM | [T1098.003 Additional Cloud Roles](https://attack.mitre.org/techniques/T1098/003/) |
| [ID010](../detections/ID010-graph-reconnaissance/README.md) Microsoft Graph directory enumeration burst | [T1087.004 Cloud Account](https://attack.mitre.org/techniques/T1087/004/), [T1069.003 Cloud Groups](https://attack.mitre.org/techniques/T1069/003/), [T1526 Cloud Service Discovery](https://attack.mitre.org/techniques/T1526/) |

ID001 observes token use and ID007 observes a risk indicator for possible token access. The consent grant in ID005 can precede token theft. [Related technique T1528](https://attack.mitre.org/techniques/T1528/)

ID008 observes cross-tenant access settings in any tenant that uses B2B, and inbound sync changes where cross-tenant synchronization is configured. Either can permit account creation or access to resources.

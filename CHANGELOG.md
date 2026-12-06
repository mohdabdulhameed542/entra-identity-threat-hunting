# Changelog

This project follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.1.0] - 2026-12-06

### Added

- Ten Microsoft Entra KQL hunts, each paired with a single-event Sigma rule and ATT&CK mapping.
- Log and licence requirements, tuning notes, and synthetic positive and negative events per hunt.
- Offline tests for table schemas, metadata and Sigma samples, run in CI together with `sigma check`.
- ID008 covers domain-based partner entries and resets of the default cross-tenant access setting.
- ID009 also matches permanent assignments completed through PIM.

### Changed

- ID004 counts only result code 500121, because 50074 is routine MFA interruption.
- ID001 takes country from `LocationDetails.countryOrRegion` and falls back to `Location` only for interactive sign-ins, since `Location` on non-interactive sign-ins is a resource region.
- ID005 presents risky consent as related to T1528 without claiming token theft.
- ID006 matches credential key IDs when both logs carry them and returns the earliest qualifying sign-in per change, service principal and IP address.

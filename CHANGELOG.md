# Changelog

This project follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Fixed

- ID006 requires matching credential key IDs when both logs contain them and returns the earliest qualifying sign-in per change, service principal, and IP address. Samples cover mismatched IDs, missing IDs, and repeated sign-ins.

### Changed

- ID005 treats risky consent as a possible precursor to token theft and lists T1528 as related context.
- Detection guides describe rule-specific setup and tuning. ID008 applies only where cross-tenant sync is configured.

## [0.1.0] - 2026-12-05

### Added

- Ten Microsoft Entra KQL hunts and single-event Sigma rules with ATT&CK mappings.
- Log and licence requirements, tuning notes, and synthetic positive and negative events.
- Offline schema, metadata, and Sigma sample tests, with validation in CI.

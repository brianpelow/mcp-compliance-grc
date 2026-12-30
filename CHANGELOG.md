# Changelog

## [Unreleased]

## 2026-12-30

### Fixed
- Responses claimed controls were "satisfied" on the strength of a keyword.
- Invented commits were returned when the history could not be read.
- Keywords matched inside longer words.

### Changed
- ISO/IEC 27001 controls use the 2022 numbering.
- Added PCI DSS 6.5.

### Added
- First architecture decision record: report evidence, not compliance.
- Security policy.

### Security
- GitHub Actions are pinned to commit hashes, and workflows run with read-only tokens unless a job needs more.
- The dependency lock file is committed, checked in CI and refreshed.

## [0.2.0] - 2026-12-13

### Changed
- Requires `fastmcp>=4.0,<5` (was `>=0.4.0`). FastMCP 4 targets the MCP 2026-07-28 specification and still serves older clients. Verified with a client round-trip: list tools and call one.
- Narratives read `OPENROUTER_API_KEY`. The server previously read `ANTHROPIC_API_KEY` while calling OpenRouter, and the README marked the key required although a template fallback exists.

### Added
- Trust boundary section in the README: stdio, no authentication, what the server can reach, and OWASP MCP07.

## [0.1.0] - 2026-04-12

### Added
- MCP server with 7 GRC tools
- SOC 2 Type II control framework
- ISO 27001 control framework
- PCI-DSS control framework
- Control-to-code evidence mapper
- Compliance narrative generator via Anthropic API
- Audit trail query tool
- Nightly agent workflow
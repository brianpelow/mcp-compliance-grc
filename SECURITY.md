# Security policy

## Reporting a vulnerability

Open a [private security advisory](https://github.com/brianpelow/mcp-compliance-grc/security/advisories/new) rather than a public issue. Expect a first response within seven days.

## Scope

Reads the repository at `GRC_REPO_PATH` and returns file names, commit subjects and matched lines to the calling agent. Point it only at repositories the agent's user may read. `OPENROUTER_API_KEY` is optional. When it is set, prompt text built from the inputs is sent to OpenRouter, a third party.

## Supported versions

Fixes go to the `main` branch. There are no maintained release branches.

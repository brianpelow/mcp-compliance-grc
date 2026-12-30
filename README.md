# mcp-compliance-grc

> MCP server for GRC workflows — maps controls to code evidence and drafts compliance narratives.

![CI](https://github.com/brianpelow/mcp-compliance-grc/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.12+-green.svg)
![MCP](https://img.shields.io/badge/MCP-compatible-purple.svg)

## Overview

`mcp-compliance-grc` is a Model Context Protocol server that brings GRC
workflows into AI agent pipelines. It maps compliance controls from SOC 2,
ISO 27001, and PCI-DSS to actual code evidence in your repositories, queries
git history, and drafts narratives. It finds candidate evidence by keyword. It does not
test controls, and it never says a control is satisfied.

Built for engineering and compliance teams in regulated financial services
and manufacturing where audit readiness is continuous, not quarterly.

## Tools exposed

| Tool | Description |
|------|-------------|
| `list_controls_tool` | List all controls for a given framework |
| `map_control_to_evidence` | Find code evidence for a specific control |
| `get_control_status` | Report how much candidate evidence a control has |
| `draft_compliance_narrative` | AI-draft a narrative for an audit finding |
| `query_audit_trail` | Query git history as an audit trail |
| `get_framework_summary` | Get evidence coverage across a framework |
| `list_open_findings` | List controls with little or no candidate evidence |

## Quick start

```bash
pip install git+https://github.com/brianpelow/mcp-compliance-grc

export OPENROUTER_API_KEY=your_key  # optional
export GRC_REPO_PATH=./your-service
export GRC_FRAMEWORK=soc2

mcp-compliance-grc
```

## Supported frameworks

| Framework | Controls | Industry |
|-----------|----------|----------|
| SOC 2 (2017 Trust Services Criteria) | CC6.1-6.3, CC7.1-7.2, CC8.1, A1.1, PI1.1 | Fintech, SaaS |
| ISO/IEC 27001:2022 Annex A | 5.24, 5.29, 5.37, 8.15, 8.25 | All regulated |
| PCI DSS v4.0.1 | 6.3, 6.4, 6.5, 7.2, 10.2, 11.3, 12.10 | Payments, fintech |

This is a selected subset of each framework, not full coverage. Control names and descriptions are paraphrased; use the published standards for the wording.

## Trust boundary

This server speaks MCP over stdio. It has no authentication of its own: it trusts the process that launched it, and any agent connected to that process can call every tool listed above. The MCP authorization specification applies to HTTP transports; a stdio server inherits the trust of its host. That is OWASP MCP07 (insufficient authentication and authorization) by design, so run it only inside a host you already trust, never exposed over a network.

What it can reach:

- **Your repository, read-only.** `query_audit_trail` runs `git log` in `GRC_REPO_PATH`. Arguments are passed as a list with a `--` separator, so tool input cannot become a git option.
- **An external model, when configured.** With `OPENROUTER_API_KEY` set, `draft_compliance_narrative` sends the control description and up to ten code-evidence snippets to OpenRouter. Without it, a template is used and nothing leaves the machine.

No tool writes to the repository or calls any other service.

Built on FastMCP 4, which targets the MCP 2026-07-28 specification and still serves clients on earlier protocol versions.

## Configuration

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENROUTER_API_KEY` | OpenRouter key for model-written narratives. Without it, a template is used. | No |
| `GRC_REPO_PATH` | Path to the repository to audit | No |
| `GRC_FRAMEWORK` | Default framework (soc2/iso27001/pcidss) | No |

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Apache 2.0 — see [LICENSE](LICENSE).
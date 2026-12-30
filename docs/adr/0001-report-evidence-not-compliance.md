# ADR 0001: Report evidence, not compliance

**Status:** Accepted
**Date:** 2026-12-30

## Context

The server called a control "satisfied" when a file name matched a keyword. An auditor would not, and an agent would repeat it as fact.

## Decision

1. Tools return `evidence_coverage` and a `basis` for each match.
2. No tool says a control passes.
3. A missing git history is an error, not an invented commit list.

## Consequences

The output needs a person to judge it. That was always true; now it says so.

"""The server reports what it found and does not invent the rest."""

from __future__ import annotations

from pathlib import Path

import pytest

from mcpgrc.core.audit_trail import AuditTrailError, query_audit_trail
from mcpgrc.core.config import GRCConfig
from mcpgrc.core.evidence import _pattern
from mcpgrc.frameworks.iso27001 import ISO27001_CONTROLS
from mcpgrc.tools.controls import get_control_status


def test_no_git_history_is_an_error(tmp_path: Path) -> None:
    with pytest.raises(AuditTrailError):
        query_audit_trail(tmp_path)


def test_iso_ids_are_from_the_2022_edition() -> None:
    limits = {5: 37, 6: 8, 7: 14, 8: 34}
    for control in ISO27001_CONTROLS:
        _, theme, number = control.id.split(".")
        assert 1 <= int(number) <= limits[int(theme)], control.id


@pytest.mark.parametrize(
    ("term", "text", "hit"),
    [
        ("ci", "specific", False),
        ("ci", "run ci now", True),
        ("log", "catalog", False),
        ("auth", "author", False),
        ("authentication", "authentication: on", True),
        ("deploy", "deployment", True),
    ],
)
def test_terms_match_words(term: str, text: str, hit: bool) -> None:
    assert bool(_pattern(term).search(text)) is hit


def test_status_never_claims_a_pass(tmp_path: Path) -> None:
    result = get_control_status(GRCConfig(repo_path=str(tmp_path)), "CC6.1")
    assert "passing" not in result
    assert "does not test" in result["basis"].replace("\n", " ")

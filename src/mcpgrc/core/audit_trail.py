"""Git history as audit trail."""

from __future__ import annotations

import subprocess
from dataclasses import dataclass
from pathlib import Path


class AuditTrailError(RuntimeError):
    """The git history could not be read. An audit trail is never filled in with samples."""


@dataclass
class AuditEntry:
    """A single entry in the git audit trail."""

    commit_hash: str
    author: str
    email: str
    date: str
    message: str
    files_changed: list[str]


def query_audit_trail(
    repo_path: Path,
    since_days: int = 90,
    author: str = "",
    path_filter: str = "",
    limit: int = 50,
) -> list[AuditEntry]:
    """Query git history as a compliance audit trail."""
    if not (repo_path / ".git").exists():
        raise AuditTrailError(f"Not a git repository: {repo_path}")

    cmd = [
        "git",
        "log",
        f"--since={since_days} days ago",
        "--format=%H%x1f%an%x1f%ae%x1f%aI%x1f%s",
        f"-n{limit}",
    ]
    if author:
        cmd.append(f"--author={author}")
    if path_filter:
        cmd.extend(["--", path_filter])

    try:
        result = subprocess.run(cmd, cwd=repo_path, capture_output=True, text=True, check=True)
        entries = []
        for line in result.stdout.strip().splitlines():
            parts = line.split("\x1f", 4)
            if len(parts) == 5:
                commit_hash, author_name, email, date, message = parts
                files_result = subprocess.run(
                    ["git", "diff-tree", "--no-commit-id", "-r", "--name-only", commit_hash],
                    cwd=repo_path,
                    capture_output=True,
                    text=True,
                    check=True,
                )
                files = files_result.stdout.strip().splitlines()
                entries.append(
                    AuditEntry(
                        commit_hash=commit_hash[:8],
                        author=author_name,
                        email=email,
                        date=date,
                        message=message,
                        files_changed=files[:10],
                    )
                )
        return entries
    except (OSError, subprocess.CalledProcessError) as exc:
        raise AuditTrailError(f"git log failed in {repo_path}") from exc

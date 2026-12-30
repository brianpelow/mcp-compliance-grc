"""ISO 27001 control definitions."""

from __future__ import annotations

from mcpgrc.frameworks.soc2 import Control

ISO27001_CONTROLS: list[Control] = [
    Control(
        id="A.5.37",
        name="Documented Operating Procedures",
        description=(
            "Operating procedures are written down and available to the people who "
            "need them."
        ),
        category="Organizational Controls",
        evidence_patterns=["runbook", "procedure", "sop", "playbook", "operational"],
        keywords=["runbooks", "SOPs", "operational procedures", "documentation"],
    ),
    Control(
        id="A.8.15",
        name="Logging",
        description=(
            "Activity, exceptions, faults and other relevant events are logged, "
            "protected and analyzed."
        ),
        category="Technological Controls",
        evidence_patterns=["log", "audit", "event", "monitor", "siem", "splunk", "dynatrace"],
        keywords=["audit logging", "event logging", "log retention", "SIEM"],
    ),
    Control(
        id="A.8.25",
        name="Secure Development Life Cycle",
        description=(
            "Rules for secure development of software and systems exist and are applied."
        ),
        category="Technological Controls",
        evidence_patterns=["sast", "sca", "security", "scan", "vulnerability", "review"],
        keywords=["secure SDLC", "security scanning", "SAST", "SCA", "code review"],
    ),
    Control(
        id="A.5.24",
        name="Incident Management Planning and Preparation",
        description=(
            "Incident management processes, roles and responsibilities are defined "
            "and communicated in advance."
        ),
        category="Organizational Controls",
        evidence_patterns=["incident", "pagerduty", "response", "escalation", "postmortem"],
        keywords=["incident response", "escalation", "postmortem", "PagerDuty"],
    ),
    Control(
        id="A.5.29",
        name="Information Security During Disruption",
        description=(
            "There is a plan to keep information security at an appropriate level "
            "during disruption."
        ),
        category="Organizational Controls",
        evidence_patterns=["backup", "recovery", "rto", "rpo", "disaster", "continuity"],
        keywords=["business continuity", "disaster recovery", "RTO", "RPO", "backups"],
    ),
]


def get_control(control_id: str) -> Control | None:
    return next((c for c in ISO27001_CONTROLS if c.id == control_id), None)


def list_controls() -> list[Control]:
    return ISO27001_CONTROLS

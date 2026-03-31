"""Audit-facing public-safe surface."""

from __future__ import annotations


class AuditSurface:
    """Shape-only audit workflow surface."""

    def action_families(self) -> dict[str, list[str]]:
        return {
            "review_actions": [
                "acknowledge-family",
                "escalate-family",
                "resolve-family"
            ],
            "governance_actions": [
                "policy-review-family",
                "access-review-family",
                "deployment-approval-family"
            ],
            "note": ["Implementation intentionally omitted."]
        }

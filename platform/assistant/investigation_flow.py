"""Pseudocode-only investigation flow for assistant surfaces."""

from __future__ import annotations


class InvestigationFlow:
    """Shape-only incident investigation flow."""

    def stages(self) -> list[dict[str, str]]:
        return [
            {"stage": "intake", "family": "incident-intake-family"},
            {"stage": "context-assembly", "family": "multi-signal-context-family"},
            {"stage": "operator-guidance", "family": "recommendation-family"},
            {"stage": "review-handoff", "family": "governance-handoff-family"}
        ]

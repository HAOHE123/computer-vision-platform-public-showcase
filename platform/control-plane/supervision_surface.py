"""Abstract supervision surfaces for orchestration and rollout control."""

from __future__ import annotations


class SupervisionSurface:
    """Shape-only supervision boundary."""

    def summarize_runtime_state(self) -> dict[str, list[str]]:
        return {
            "state_families": [
                "capture-health-family",
                "analysis-health-family",
                "incident-pressure-family"
            ],
            "control_families": [
                "pause-family",
                "resume-family",
                "handoff-family"
            ],
            "note": ["Implementation intentionally omitted."]
        }


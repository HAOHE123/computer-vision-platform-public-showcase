"""Public-safe correlation surfaces for multi-camera reasoning."""

from __future__ import annotations


class CorrelationSurface:
    """Shape-only boundary for cross-camera signal correlation."""

    def correlate(self) -> dict[str, list[str]]:
        return {
            "input_families": [
                "detection-envelope-family",
                "source-group-family",
                "time-window-family"
            ],
            "output_families": [
                "incident-candidate-family",
                "cross-camera-trace-family",
                "operator-escalation-family"
            ],
            "note": ["Implementation intentionally omitted."]
        }


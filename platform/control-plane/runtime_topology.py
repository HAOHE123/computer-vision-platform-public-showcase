"""Pseudocode-only topology surfaces for control-plane modeling."""

from __future__ import annotations


class RuntimeTopology:
    """Describes abstract deployment and supervision groupings."""

    def describe(self) -> dict[str, list[str]]:
        return {
            "capture_families": [
                "fixed-camera-group",
                "mobile-camera-group",
                "archival-replay-group"
            ],
            "control_families": [
                "supervision-family",
                "deployment-family",
                "incident-coordination-family"
            ],
            "note": [
                "Implementation intentionally omitted.",
                "Topology naming is public-safe and not a private mirror."
            ]
        }


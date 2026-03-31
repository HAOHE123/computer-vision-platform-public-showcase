"""Public-safe fleet orchestration shell."""

from __future__ import annotations


class EdgeFleetSurface:
    """Shape-only edge fleet surface."""

    def rollout_families(self) -> dict[str, list[str]]:
        return {
            "fleet_groups": [
                "site-family",
                "device-class-family",
                "camera-density-family"
            ],
            "rollout_lanes": [
                "observe-lane",
                "shadow-lane",
                "active-lane"
            ],
            "health_signals": [
                "capture-health-family",
                "inference-health-family",
                "uplink-health-family"
            ]
        }


"""Abstract vision runtime interfaces for the public showcase."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class FrameEnvelope:
    source_family: str
    capture_mode: str
    timestamp_hint: str


@dataclass(slots=True)
class DetectionEnvelope:
    signal_family: str
    confidence_band: str
    downstream_action: str


class DetectionRuntime:
    """Shape-only runtime for multi-camera analysis."""

    def analyze_frame(self, frame: FrameEnvelope) -> list[DetectionEnvelope]:
        raise NotImplementedError("Private implementation omitted.")


class MonitoringCoordinator:
    """Shape-only coordinator for monitoring families."""

    def supervise_group(self, source_group: str) -> dict[str, str]:
        raise NotImplementedError("Private implementation omitted.")


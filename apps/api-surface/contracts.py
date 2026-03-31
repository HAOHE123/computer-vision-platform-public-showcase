"""Abstract API families for the public showcase.

Implementation intentionally omitted.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class EventRecord:
    family: str
    summary: str
    severity: str


@dataclass(slots=True)
class SourceDescriptor:
    family: str
    status_hint: str
    deployment_scope: str


@dataclass(slots=True)
class ModelDescriptor:
    family: str
    stage: str
    execution_hint: str


@dataclass(slots=True)
class DeploymentDescriptor:
    family: str
    environment: str
    runtime_class: str


class EventSurface:
    """Public-safe event family surface."""

    def list_event_families(self) -> list[EventRecord]:
        raise NotImplementedError("Private implementation omitted.")


class SourceSurface:
    """Public-safe source family surface."""

    def list_source_families(self) -> list[SourceDescriptor]:
        raise NotImplementedError("Private implementation omitted.")


class MonitoringSurface:
    """Public-safe monitoring family surface."""

    def open_monitoring_family(self, family_name: str) -> dict[str, str]:
        raise NotImplementedError("Private implementation omitted.")


class DeploymentSurface:
    """Public-safe deployment family surface."""

    def list_deployment_families(self) -> list[DeploymentDescriptor]:
        raise NotImplementedError("Private implementation omitted.")


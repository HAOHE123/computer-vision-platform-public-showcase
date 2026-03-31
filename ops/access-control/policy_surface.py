"""RBAC-ready public policy surface."""

from __future__ import annotations


class AccessPolicySurface:
    """Abstract role-to-capability mapping surface."""

    def capability_matrix(self) -> dict[str, list[str]]:
        return {
            "operator": ["overview.read", "monitoring.observe", "assistant.ask"],
            "reviewer": ["incident.review", "event.annotate", "assistant.ask"],
            "engineer": ["deployment.inspect", "source.manage", "assistant.inspect"],
            "admin": ["policy.manage", "access.review", "deployment.control"]
        }


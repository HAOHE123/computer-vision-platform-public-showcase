"""Context families for a public-safe assistant shell."""

from __future__ import annotations


ASSISTANT_CONTEXT_FAMILIES = {
    "operator-guidance": [
        "monitoring-summary-family",
        "incident-intake-family",
        "playbook-hint-family"
    ],
    "engineering-investigation": [
        "runtime-health-family",
        "deployment-state-family",
        "model-behavior-family"
    ],
    "governance-review": [
        "role-capability-family",
        "review-action-family",
        "audit-summary-family"
    ]
}

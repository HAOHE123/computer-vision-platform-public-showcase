"""Abstract query families for public-safe API surfaces."""

from __future__ import annotations


QUERY_FAMILIES = {
    "event-query-family": [
        "time-window-band",
        "severity-band",
        "source-group-band",
        "incident-review-band"
    ],
    "source-query-family": [
        "deployment-scope-band",
        "runtime-state-band",
        "camera-group-band"
    ],
    "model-query-family": [
        "task-family-band",
        "rollout-stage-band",
        "edge-compatibility-band"
    ],
    "assistant-query-family": [
        "operational-help-band",
        "incident-investigation-band",
        "governance-review-band"
    ]
}

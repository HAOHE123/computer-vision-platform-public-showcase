"""Public-safe review path families for governed operations."""

from __future__ import annotations


REVIEW_PATHS = {
    "operator-to-reviewer": [
        "incident-acknowledgement-family",
        "evidence-attachment-family",
        "review-request-family"
    ],
    "reviewer-to-engineer": [
        "runtime-investigation-family",
        "deployment-question-family",
        "model-behavior-question-family"
    ],
    "engineer-to-admin": [
        "policy-exception-family",
        "access-change-family",
        "fleet-control-approval-family"
    ]
}

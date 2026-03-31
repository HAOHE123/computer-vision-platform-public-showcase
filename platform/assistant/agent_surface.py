"""Abstract assistant surface for public showcase purposes."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class AssistantRequest:
    intent_family: str
    context_family: str
    urgency_band: str


class AssistantSurface:
    """Shape-only LLM and agent assistance boundary."""

    def respond(self, request: AssistantRequest) -> dict[str, str]:
        raise NotImplementedError("Private implementation omitted.")


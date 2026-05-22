"""Model factory — swap providers without changing architecture code."""

from agno.models.base import Model
from agno.models.openai import OpenAIChat

from agent_arch_evol.config import get_settings


def get_default_model() -> Model:
    """Return the default chat model (OpenAI). Override via AGNO_DEFAULT_MODEL."""
    settings = get_settings()
    return OpenAIChat(id=settings.agno_default_model)

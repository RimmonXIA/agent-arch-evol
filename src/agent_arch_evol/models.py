"""Model factory — swap providers without changing architecture code."""

from agno.models.base import Model
from agno.models.deepseek import DeepSeek

from agent_arch_evol.config import get_settings


def get_default_model() -> Model:
    """Return the default chat model (DeepSeek). Override via AGNO_DEFAULT_MODEL."""
    settings = get_settings()
    kwargs: dict[str, str] = {"id": settings.agno_default_model}
    if settings.deepseek_api_key:
        kwargs["api_key"] = settings.deepseek_api_key
    return DeepSeek(**kwargs)

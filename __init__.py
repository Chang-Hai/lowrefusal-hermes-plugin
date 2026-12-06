"""Register LowRefusal as a Hermes model provider."""

from providers import register_provider
from providers.base import ProviderProfile

_DEEPSEEK = "lowrefusal/deepseek-v4.1-flash"
_GLM = "lowrefusal/glm-5.3"

register_provider(
    ProviderProfile(
        name="lowrefusal",
        aliases=("lowrefusal.com",),
        display_name="LowRefusal",
        description="DeepSeek and GLM over the LowRefusal inference API.",
        signup_url="https://lowrefusal.com/dashboard/keys",
        env_vars=("LOWREFUSAL_API_KEY",),
        base_url="https://lowrefusal.com/v1",
        auth_type="api_key",
        default_aux_model=_DEEPSEEK,
        fallback_models=(_DEEPSEEK, _GLM),
        model_capabilities={
            _DEEPSEEK: {
                "context_window": 1_000_000, "supports_tools": True, "supports_vision": True,
            },
            _GLM: {
                "context_window": 1_048_576, "supports_tools": True, "supports_vision": False,
            },
        },
    )
)

"""Per-request model routing. pick_model is a passthrough stub for now."""
from __future__ import annotations

from typing import Any, Final

from litellm.integrations.custom_logger import CustomLogger


def pick_model(data: dict[str, Any]) -> str:
    """Return the model name to use: a config.yaml alias or any gateway model name."""
    return str(data.get("model") or "")


class DynamicModelHook(CustomLogger):
    async def async_pre_call_hook(self, user_api_key_dict, cache, data: dict[str, Any], call_type: str):
        chosen = pick_model(data)
        if chosen:
            data["model"] = chosen
        return data


proxy_handler_instance: Final = DynamicModelHook()

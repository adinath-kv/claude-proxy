"""Print each proxy call to stdout, grouped by Claude Code prompt id."""
from __future__ import annotations

import json
from collections import defaultdict
from datetime import datetime, timezone
from typing import Any, Final

from litellm.integrations.custom_logger import CustomLogger

from litellm_hooks.correlation import correlation_from_proxy_data, trace_group_id

_BODY_KEYS: Final = ("model", "system", "messages", "tools", "tool_choice", "max_tokens", "stream", "thinking")

_seq_by_group: defaultdict[str, int] = defaultdict(int)


def format_network_call(data: dict[str, Any], call_type: str) -> str:
    corr = correlation_from_proxy_data(data)
    group_id = trace_group_id(corr)
    _seq_by_group[group_id] += 1
    entry = {
        "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "session_id": corr["session_id"],
        "request_class": corr["request_class"],
        "body": {key: data[key] for key in _BODY_KEYS if data.get(key) is not None},
    }
    header = f"===== prompt {group_id} · call #{_seq_by_group[group_id]} · {call_type} ====="
    return f"{header}\n{json.dumps(entry, indent=2, default=str)}"


class PromptLogHook(CustomLogger):
    async def async_pre_call_hook(self, user_api_key_dict, cache, data: dict[str, Any], call_type: str):
        print(format_network_call(data, call_type), flush=True)
        return None


proxy_handler_instance: Final = PromptLogHook()

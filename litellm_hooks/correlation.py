"""Claude Code prompt / session ids from LiteLLM proxy request data."""
from __future__ import annotations

import uuid
from typing import Any, Mapping


def _pick_header(headers: Mapping[str, Any], name: str) -> str | None:
    for key, value in headers.items():
        if str(key).lower() == name and value:
            return str(value).split(",")[0].strip() or None
    return None


def _headers(data: Mapping[str, Any]) -> Mapping[str, Any]:
    for key in ("metadata", "proxy_server_request"):
        headers = (data.get(key) or {}).get("headers")
        if isinstance(headers, dict):
            return headers
    return {}


def correlation_from_proxy_data(data: Mapping[str, Any]) -> dict[str, str | None]:
    headers = _headers(data)
    return {
        "prompt_id": _pick_header(headers, "x-claude-code-prompt-id"),
        "session_id": _pick_header(headers, "x-claude-code-session-id"),
        "request_class": _pick_header(headers, "x-claude-code-request-class"),
    }


def trace_group_id(corr: Mapping[str, str | None]) -> str:
    if corr.get("prompt_id"):
        return str(corr["prompt_id"])
    if corr.get("session_id"):
        return f"_session_{corr['session_id']}"
    return f"_orphan_{uuid.uuid4()}"

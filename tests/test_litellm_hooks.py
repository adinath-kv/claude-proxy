import json

from litellm_hooks.correlation import correlation_from_proxy_data, trace_group_id
from litellm_hooks.model_select import pick_model
from litellm_hooks.prompt_log import format_network_call


def test_correlation_from_headers():
    data = {
        "model": "m",
        "metadata": {
            "headers": {
                "x-claude-code-prompt-id": "p-123",
                "x-claude-code-session-id": "s-456",
            }
        },
    }
    corr = correlation_from_proxy_data(data)
    assert corr["prompt_id"] == "p-123"
    assert corr["session_id"] == "s-456"
    assert trace_group_id(corr) == "p-123"


def test_pick_model_passthrough():
    assert pick_model({"model": "some-model"}) == "some-model"


def test_format_network_call_groups_by_prompt():
    data = {
        "model": "some-model",
        "messages": [{"role": "user", "content": "hi"}],
        "metadata": {"headers": {"x-claude-code-prompt-id": "grp-1"}},
    }
    first = format_network_call(data, "anthropic_messages")
    second = format_network_call(data, "anthropic_messages")
    assert first.startswith("===== prompt grp-1 · call #1")
    assert second.startswith("===== prompt grp-1 · call #2")
    entry = json.loads(first.split("\n", 1)[1])
    assert entry["body"]["messages"][0]["content"] == "hi"
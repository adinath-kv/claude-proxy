# litellm-cc-gateway

Local LiteLLM proxy (Docker, `127.0.0.1:4000`) that lets Claude Code use any model on the org gateway. Default model: DeepSeek (`deepseek-v4.1-flash`).

## Quick start

```bash
cd ~/claude-proxy
[ -f .env ] || cp .env.example .env   # first time only, then fill in LITELLM_GATEWAY_KEY and LITELLM_MASTER_KEY
docker compose up -d

source .env && source scripts/claude-code-env.sh
claude
```

Watch per-prompt logs: `docker compose logs -f litellm`
Stop: `docker compose down`

## Using a different model

Any model the gateway serves works directly:

```bash
claude --model anthropic/claude-sonnet-4-6
claude --model openai/gpt-4.1
```

Inside a session: `/model anthropic/claude-sonnet-4-6`

List what the gateway serves:

```bash
source .env && curl -s "$LITELLM_GATEWAY_URL/v1/models" -H "Authorization: Bearer $LITELLM_GATEWAY_KEY" \
  | python3 -c "import sys,json; print('\n'.join(m['id'] for m in json.load(sys.stdin)['data']))"
```

Change the default: set `CLAUDE_MODEL` in `.env`, then open a new terminal (or re-run the `source` line).

## Adding a model alias

Add an entry to `model_list` in `config.yaml`, above the `"*"` catch-all:

```yaml
  - model_name: sonnet                                    # name you pass to claude --model
    litellm_params:
      model: litellm_proxy/anthropic/claude-sonnet-4-6    # litellm_proxy/<gateway model name>
      api_base: os.environ/LITELLM_GATEWAY_URL
      api_key: os.environ/LITELLM_GATEWAY_KEY
```

```bash
docker compose restart
claude --model sonnet
```

FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    LITELLM_LOCAL_MODEL_COST_MAP=True

RUN pip install "litellm[proxy]==1.112.2"

WORKDIR /app
COPY config.yaml ./
COPY litellm_hooks ./litellm_hooks

EXPOSE 4000
CMD ["litellm", "--config", "/app/config.yaml", "--host", "0.0.0.0", "--port", "4000"]

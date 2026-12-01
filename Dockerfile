FROM python:3.13-slim

# eSpeak NG : backend de phonétisation utilisé par phonemizer.
RUN apt-get update \
    && apt-get install -y --no-install-recommends espeak-ng \
    && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:0.13 /uv /usr/local/bin/uv

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never

WORKDIR /app

# Dépendances d'abord (couche mise en cache tant que uv.lock ne change pas).
COPY pyproject.toml uv.lock .python-version README.md ./
RUN uv sync --locked --no-dev --no-install-project

# Le code résout le catalogue relativement au dépôt (src/rebus/../../catalogue) :
# on garde donc la même arborescence sous /app.
COPY src ./src
COPY catalogue ./catalogue
RUN uv sync --locked --no-dev

EXPOSE 8000
CMD ["/app/.venv/bin/rebus", "serve", "--host", "0.0.0.0", "--port", "8000"]

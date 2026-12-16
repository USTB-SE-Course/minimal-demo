FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:0.9.0 /uv /uvx /bin/
WORKDIR /app

COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev \
    --no-install-project
COPY . .
RUN uv sync --locked --no-dev

CMD exec uv run --no-sync python -c "from \
    minimal_demo.versions import select_latest_version; \
    print(select_latest_version(['1.9.0', '1.10.0']))"

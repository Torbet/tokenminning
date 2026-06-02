# Tokenminning

A daily prompt-minimising word game. Players get six attempts to write the shortest prompt that makes an LLM answer the daily question correctly.

## Stack

- Frontend: Bun, Vite, React, TypeScript, TanStack Router, Tailwind, shadcn-style components.
- Backend: FastAPI, SQLAlchemy, Pydantic, PydanticAI, UV.
- Database: PostgreSQL via Docker Compose.
- Model: Gemini free tier through PydanticAI, default `google:gemini-2.5-flash-lite`.

## Run

```bash
cp .env.example .env
docker compose up -d
uv sync
uv run fastapi dev backend/app/main.py
```

In another terminal:

```bash
cd frontend
bun install
bun run dev
```

Open `http://localhost:5173`.

The backend requires `GOOGLE_API_KEY` for live judging. Without it, the UI shows the model as unavailable instead of using any paid fallback.

## Test

```bash
uv run pytest
cd frontend && bun run test
```

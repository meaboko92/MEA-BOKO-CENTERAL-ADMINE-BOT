# Phase 1 — Central Admin Foundation

## Scope delivered
- FastAPI application entry point.
- Versioned API router under `/api/v1`.
- Health endpoint at `GET /api/v1/health`.
- Typed environment configuration.
- CORS allowlist controlled by environment configuration.
- Optional PostgreSQL connectivity check. The API reports `not_configured` when no database URL is supplied; it does not pretend a database is connected.
- Docker image and Compose service.
- Initial smoke tests.

## Run locally
1. Copy `.env.example` to `.env`.
2. Create a virtual environment and install `requirements.txt`.
3. Run `uvicorn app.main:app --reload`.
4. Open `/docs` and `/api/v1/health`.

No production database, authentication provider, Telegram bot, payment provider, or external AI integration is configured in this phase. Existing MEA BOKO Supabase projects, Cloudflare Workers, Make scenarios, Telegram bots, and Coffee infrastructure are not modified.

## Next phase
Inspect existing data ownership and authentication requirements, then design RBAC and database models without copying Coffee records into the Super App database.

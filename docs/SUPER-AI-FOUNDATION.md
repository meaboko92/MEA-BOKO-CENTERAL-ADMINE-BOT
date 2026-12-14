# MEA BOKO SUPER AI — Foundation and Implementation Plan

## Status

This is the first reviewable foundation change for the MEA BOKO SUPER AI implementation.

- Repository: `meaboko92/MEA-BOKO-CENTERAL-ADMINE-BOT`
- Development branch: `feature/mea-boko-super-ai-foundation`
- Base branch: `main`
- Scope of this change: architecture, integration contracts, security and staged rollout documentation.
- Runtime status: this repository currently contains a master build prompt and a Supabase MCP setup command; it does not yet contain an application backend or frontend to deploy. This PR therefore does not claim that an application has been built or deployed.

## Product objective

Build one MEA BOKO SUPER AI command platform with a central AI gateway and modular departments. Preserve the identity and data boundaries of existing MEA BOKO apps; do not merge their user experiences or databases indiscriminately.

### Authority and responsibilities

| System | Responsibility |
|---|---|
| ChatGPT / OpenAI API | Primary AI provider through a server-side provider adapter. A ChatGPT subscription is not an API credential; API usage requires a separately configured API key and billing. |
| Grok / xAI API | Optional secondary provider, selected by policy or administrator configuration. |
| GitHub | Source control, code review, CI and deployment definitions. |
| Supabase | Reuse the existing Supabase project and schema where appropriate; inspect before migration. Do not create a competing production database by default. |
| Make | Workflow orchestration and external SaaS automation. Keep existing working scenarios intact. |
| Telegram | User/admin messaging channel routed through authenticated backend webhooks. |
| Base44 | Existing app UI integration through documented HTTPS endpoints/webhooks; Base44 changes require access in Base44 itself. |
| Canva / Video Studio / social connectors | Specialized tools behind explicit integration adapters and permission checks. |

## Target architecture

1. **API boundary:** versioned backend API, authentication, role-based access control, request validation and rate limiting.
2. **Central AI gateway:** provider-neutral interface, primary OpenAI provider, optional xAI provider, department routing, usage logging and safe fallbacks.
3. **Department services:** marketplace, coffee, Sell & Rent, CRM, payments, marketing, communications, analytics, training and other approved modules. Departments share common identity and integration services but retain domain-specific data models.
4. **Integration registry:** records provider, enabled state, configuration state, health-check timestamp and non-sensitive error summaries. Never return credentials.
5. **Automation boundary:** Make scenarios call authenticated backend endpoints. Webhooks are validated, idempotent where possible, and logged without secrets.
6. **Data layer:** reuse existing Supabase/Postgres structures after schema review; migrations must be additive and reversible. No destructive schema changes in the foundation phase.
7. **Admin console:** one command dashboard showing module health, AI usage, integration state, pending approvals and audit events.

## Existing-system preservation rules

- Do not replace, rename, or disable existing GitHub repositories, Supabase projects, Make scenarios, Telegram bots, Base44 apps or social connections as part of this foundation change.
- Do not copy production records into a new database.
- Do not change current webhook URLs, bot tokens, OAuth connections or deployment settings without a separately reviewed change.
- Keep coffee marketplace functions distinct from Sell & Rent while exposing both through the shared admin layer.
- Treat connected services as unavailable until their actual connection and health are verified; never display a false “connected” state.
- All secrets stay in provider secret stores or deployment environment variables, never in source control, client bundles, logs or documentation.

## Current integration baseline (must be re-verified before activation)

The connected Make workspace was previously inspected and showed:
- Central AI Brain scenario `9039042`: active.
- Telegram Gateway scenario `9040002`: active.
- Base44-to-Central-AI bridge `9040786`: inactive; its previous design included a shared bearer credential in the scenario configuration. Rotate that credential and move it to a secure secret before any reactivation.
- Website Chat scenario `9133797`: inactive and incomplete (webhook-only).

These are observations, not deployment guarantees. Re-check each scenario and its connections immediately before changing it. Do not activate the Base44 bridge until authentication is repaired and tested.

## Delivery phases

### Phase 0 — inventory and safety
- Map repository files, active deployments, Supabase schemas, Make scenarios, Telegram webhook configuration and Base44 endpoints.
- Record owners, environment names and rollback paths without copying secret values.
- Confirm current production behavior and baseline tests.

### Phase 1 — application foundation
- Add backend entry point, configuration validation, health endpoint, structured logging and test harness.
- Add CI for linting, type checks and tests.
- Add local development instructions and a safe example environment file.

### Phase 2 — identity and data
- Integrate existing Supabase authentication/data according to the verified schema.
- Add RBAC and audit events.
- Use additive migrations only; test migrations against a disposable environment first.

### Phase 3 — central AI gateway
- Implement an OpenAI-compatible provider adapter as primary.
- Implement optional xAI/Grok adapter as secondary.
- Store keys server-side only. Support provider timeouts, usage limits, model allowlists, error handling and administrator-controlled routing.
- Never expose internal prompts, provider keys or private user data to client applications.

### Phase 4 — integrations
- Connect Make and Telegram through signed/authenticated endpoints.
- Integrate Base44 using its supported webhook/API configuration, after access and secret rotation are confirmed.
- Add Canva, Video Studio and social integrations only through verified provider APIs and explicit permissions.

### Phase 5 — admin dashboard and departments
- Deliver system health and integration status first.
- Add department modules incrementally, keeping Coffee and Sell & Rent separate.
- Add approvals for publishing, payments, account changes and other sensitive actions.

### Phase 6 — staging and production
- Deploy to staging first.
- Run smoke tests, integration tests, security checks and rollback rehearsal.
- Open a separate production deployment PR only after staging evidence is available.
- Never auto-merge or deploy a production change solely because a branch or PR exists.

## Acceptance criteria

- Existing production systems remain unchanged by the foundation PR.
- No secrets are committed.
- CI runs on pull requests.
- Backend health and configuration validation tests pass.
- Provider adapters fail closed when credentials are absent.
- Integration status distinguishes `CONNECTED`, `NOT_CONFIGURED`, `ERROR` and `DISABLED`.
- Webhook authentication and replay/idempotency behavior are tested.
- Supabase changes are additive, reviewed and reversible.
- Deployment instructions identify staging, production and rollback steps.
- The PR lists exactly which files changed and clearly states what has not yet been deployed.

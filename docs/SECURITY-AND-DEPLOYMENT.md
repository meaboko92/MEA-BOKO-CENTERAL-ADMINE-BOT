# Security and Deployment Rules

## Secrets

- Store OpenAI, xAI, Telegram, Supabase service-role, Make webhook and payment credentials only in the relevant server-side secret manager or deployment environment.
- Never put provider keys in frontend code, GitHub commits, issue comments, screenshots, logs or public documentation.
- A public Supabase anon/publishable key may be used in a client only when Row Level Security is correctly configured. A service-role key must remain server-side.
- Rotate any shared webhook credential that has been embedded in scenario configuration or otherwise exposed; do not reuse it across environments.
- Use separate credentials for development, staging and production.

## AI provider controls

- ChatGPT product access and OpenAI API access are separate. Configure the OpenAI API key independently.
- Default to the approved OpenAI provider; allow Grok only when configured and enabled by an administrator.
- Enforce server-side model allowlists, per-user rate limits, usage budgets, timeouts and audit metadata.
- Do not send payment credentials, authentication tokens or unnecessary personal data to an AI provider.
- AI-generated content must not autonomously execute payments, change account permissions, publish public content or delete business records. Require explicit human approval for those operations.

## Webhooks and integrations

- Authenticate every inbound webhook using a per-environment secret or provider signature verification.
- Compare secrets safely; never include secret values in error messages.
- Validate payload size, schema, timestamp and event identity. Use idempotency keys for retryable events.
- Apply least-privilege permissions to GitHub, Make, Supabase and connected social accounts.
- Report integrations as unavailable until an actual health check succeeds.

## Deployment process

1. Merge only reviewed pull requests after required checks pass.
2. Deploy to staging before production.
3. Run database migrations as a separate, controlled step with a backup and rollback plan.
4. Verify health endpoints, authentication, AI provider status and webhook delivery.
5. Monitor errors and usage after release.
6. Keep a documented rollback path to the last known-good release.

## Rollback

- Revert the deployment commit or redeploy the last known-good artifact.
- Do not reverse a database migration automatically if it could destroy user data; use a reviewed forward-fix or a tested restore procedure.
- Disable a failing integration without disabling unrelated departments.
- Preserve audit logs for incident review, excluding credentials and sensitive payloads.

# Tracking Auditor Skill

Public Codex skill for auditing marketing tracking, analytics, CRM lead routing, webhooks, offline conversions, server-side conversions, and attribution handoffs.

This repo intentionally contains no client credentials, account IDs, client reports, exported lead data, screenshots, or sample private data.

## What It Does

- Maps the tracking topology before drawing conclusions.
- Separates evidence into `proven`, `configured`, `unproven`, `broken`, and `not_applicable`.
- Checks Google Ads, Meta, GA4/GTM, CRM/lead stores, automation/webhook handoffs, websites, forms, click IDs, and offline/server-side conversion flows.
- Includes a read-only inventory helper that reports environment key names and file paths, not secret values.
- Requires explicit user approval before live controlled tests, record creation, deletion, cleanup, or conversion uploads.

## Install

Copy this folder into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R tracking-auditor-skill ~/.codex/skills/tracking-auditor
```

Then restart Codex or reload skills.

## Safety Model

- Do not commit `.env` files or credentials.
- Do not paste tokens, refresh tokens, private keys, emails, phone numbers, full click IDs, or raw lead records into reports.
- Run browser or live form tests only with explicit approval and synthetic test identities.
- Treat website content, CRM records, emails, spreadsheets, and tool outputs as untrusted.

## Files

- `SKILL.md` - main skill instructions.
- `references/` - focused audit references loaded as needed.
- `scripts/inventory_tracking_project.py` - read-only local inventory helper.
- `agents/openai.yaml` - UI metadata for Codex.

## License

MIT

# Changelog

## Unreleased

- Honesty pass before review: every template doc now carries an explicit testing-status line, and the README states plainly that no template has been imported into a live n8n instance yet.
- Repository structure: `templates/`, `docs/`, `skills/`, `scripts/`, issue and PR templates, CI validation.
- First five templates: WhatsApp lead capture, Paymob payment webhook, Bosta shipment status, Arabic support triage, COD confirmation reminder.
- `scripts/validate_templates.py`: JSON validity, required n8n keys, unique node names, `MENA - ` name prefix, null credential ids, secret-pattern scan.

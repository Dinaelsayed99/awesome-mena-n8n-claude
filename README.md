# awesome-mena-n8n-claude

Plug-and-play **n8n workflow templates** and **Claude Code skills** for businesses in the Middle East and North Africa: WhatsApp, Paymob, Bosta, Moyasar, Salla, cash-on-delivery commerce, and Arabic-language customer support.

Every template here is a **starter**: it is documented, structurally validated, and honest about what you must configure. None of them are production guarantees, and none of them have been imported into a live n8n instance yet.

## Status of these templates

Structurally validated, not yet run live. Each template parses as JSON, its node wiring and credential placeholders are checked by `scripts/validate_templates.py`, and every doc carries the same line: **not tested against a live account and not yet imported into a real n8n instance — structurally validated only**.

What that means in practice: the files are built to n8n's exported-workflow shape and should import, but the first import and the first run are yours to do with your own credentials. If an import fails, that is a bug worth reporting.

## Why this exists

MENA operators rebuild the same five integrations from scratch every time: a WhatsApp lead form that lands in a sheet, a Paymob webhook that becomes an invoice, a Bosta shipment status that reaches the customer, an Arabic support ticket that needs triage, a COD order that needs a confirmation call. These templates give you a working starting point and a short doc instead of a blank canvas.

## Quick start

1. Install n8n (self-hosted or cloud).
2. In n8n: **Workflows -> Import from File**, pick a file from `templates/`. That is the documented import path; we have not yet run it end to end on a live instance, so treat the first import as part of your own testing.
3. Open the workflow, replace every `REPLACE_ME...` placeholder and pick your own credentials. No template ships with a key, a token, a phone number, or a spreadsheet ID.
4. Read the matching doc in `docs/` before switching the workflow on. Each one lists the credentials, the test steps, and the safety notes.
5. Test with your own number or a sandbox account first.

## Templates

| # | Template | What it does | Doc |
|---|----------|--------------|-----|
| 01 | WhatsApp lead capture to sheet | Takes a lead from a WhatsApp message or form and appends it to a sheet with a duplicate check | [docs/01](docs/01-whatsapp-lead-capture-to-sheet.md) |
| 02 | Paymob payment webhook to invoice | Verifies a Paymob transaction webhook (HMAC) and records a paid invoice | [docs/02](docs/02-paymob-payment-webhook-to-invoice.md) |
| 03 | Bosta shipment status notifications | Polls or receives Bosta shipment status and notifies the customer | [docs/03](docs/03-bosta-shipment-status-notifications.md) |
| 04 | Arabic support ticket triage | Classifies incoming Arabic support messages and routes them | [docs/04](docs/04-arabic-support-ticket-triage.md) |
| 05 | COD confirmation reminder | Reminds a cash-on-delivery customer to confirm the order before dispatch | [docs/05](docs/05-cod-confirmation-reminder.md) |

## Claude Code skills

`skills/` holds Claude Code skills that pair with the templates: instructions an agent can load to build, adapt, and review n8n workflows for MENA providers. See [skills/README.md](skills/README.md).

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). Short version: one template JSON plus one doc per contribution, no secrets ever, honest status, MENA relevance explained.

Good first issues are listed in [docs/GOOD-FIRST-ISSUES.md](docs/GOOD-FIRST-ISSUES.md).

## Validate before you push

```bash
python3 scripts/validate_templates.py
```

The same check runs in CI on every pull request (`.github/workflows/validate.yml`): valid JSON, required n8n keys, unique node names, `MENA - ` name prefix, null credential ids, and a scan for common secret patterns.

## Safety

- No credentials, tokens, phone numbers, spreadsheet IDs, or customer data are stored in this repository. Use placeholders.
- Payment and messaging templates document signature verification, consent, opt-out, and rate limits where they apply.
- Templates are starting points. Test them on your own account before they touch a real customer.

## License

MIT. See [LICENSE](LICENSE).

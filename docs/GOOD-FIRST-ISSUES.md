# Good first issues

Twelve scoped contributions, each small enough to finish in an evening and each with an obvious definition of done. Claim one by opening an issue that names it, then follow [CONTRIBUTING.md](../CONTRIBUTING.md).

Every issue has the same shape: one template JSON, one doc, validator passing, no secrets.

| # | Title | Provider / area | Definition of done |
|---|-------|-----------------|--------------------|
| 1 | Salla new-order webhook to a fulfilment sheet | Salla | `templates/06-salla-order-to-fulfilment-sheet.json` + doc; dedupe on order id; no customer PII beyond what the sheet needs |
| 2 | Moyasar payment link follow-up reminder | Moyasar | `templates/07-moyasar-payment-link-reminder.json` + doc; stop condition once paid; currency stated |
| 3 | Bosta pickup request after order confirmation | Bosta | `templates/08-bosta-pickup-request.json` + doc; idempotency on order id |
| 4 | Arabic WhatsApp template-message sender with window check | WhatsApp Cloud API | `templates/09-whatsapp-template-message-window.json` + doc; documents the 24-hour rule and opt-out |
| 5 | COD order cancellation after N failed confirmations | COD commerce | `templates/10-cod-cancel-after-failed-confirmations.json` + doc; counter stored, stop condition clear |
| 6 | Arabic receipt OCR into an expense sheet | Claude / vision | `templates/11-arabic-receipt-to-expense-sheet.json` + doc; totals in EGP, one row per receipt, duplicate guard |
| 7 | Abandoned cart message for Salla | Salla | `templates/12-salla-abandoned-cart.json` + doc; consent and opt-out respected |
| 8 | Shipment delay notification using Bosta status timestamps | Bosta | `templates/13-bosta-delay-notification.json` + doc; threshold configurable |
| 9 | Arabic support reply draft with Claude, human approval step | Claude | `templates/14-arabic-reply-draft-approval.json` + doc; nothing sends without approval |
| 10 | Monthly VAT summary sheet from invoices | Finance | `templates/15-monthly-vat-summary.json` + doc; states that it is a summary, not a tax filing |
| 11 | Paymob refund webhook to the invoice record | Paymob | `templates/16-paymob-refund-webhook.json` + doc; HMAC verification documented |
| 12 | n8n error workflow that posts to a Slack or Telegram channel | Core | `templates/17-error-alert-workflow.json` + doc; no secrets in the payload |

## Rules for every issue

- The workflow name starts with `MENA - `.
- Placeholders only: `REPLACE_ME...`, credential names with `id: null`.
- The doc lists the provider docs URL and the date you checked it.
- Say honestly whether you tested it against a live account or only imported it.
- `python3 scripts/validate_templates.py` passes.

## n8n Workflow Templates for MENA Businesses

Starter templates for common automation needs in Egypt and the wider MENA region. Each template is an importable n8n workflow JSON plus a short setup doc. **They are starting points**: replace every `REPLACE_ME` placeholder with your own credentials/IDs, follow the doc's test steps, and verify against each provider's current API documentation before production use. No template in this repo contains real credentials.

| # | Template | What it does | Doc |
|---|----------|--------------|-----|
| 01 | WhatsApp Lead Capture to Google Sheet | Captures WhatsApp messages as leads in a sheet/CRM and sends an Arabic acknowledgement | [docs/01-whatsapp-lead-capture-to-sheet.md](docs/01-whatsapp-lead-capture-to-sheet.md) |
| 02 | Paymob Payment Webhook to Invoice + Notification | Handles a Paymob payment callback, creates an invoice in your system, notifies the customer | [docs/02-paymob-payment-webhook-to-invoice.md](docs/02-paymob-payment-webhook-to-invoice.md) |
| 03 | Bosta Shipment Status WhatsApp Notifications | Polls Bosta shipments and sends customers Arabic status updates | [docs/03-bosta-shipment-status-notifications.md](docs/03-bosta-shipment-status-notifications.md) |
| 04 | Arabic Support Ticket Triage | Classifies Arabic support messages by keyword and routes urgent ones to the team | [docs/04-arabic-support-ticket-triage.md](docs/04-arabic-support-ticket-triage.md) |
| 05 | COD Order Confirmation Reminder (WhatsApp) | Reminds customers to confirm cash-on-delivery orders, reducing failed deliveries | [docs/05-cod-confirmation-reminder.md](docs/05-cod-confirmation-reminder.md) |

### How to use a template

1. In n8n: **Workflows → Import from file** and choose the JSON from `templates/`.
2. Open the matching doc in `docs/` and follow **Setup steps** — create the listed credentials in n8n and replace all `REPLACE_ME` placeholders.
3. Run the doc's **Test steps** (test mode / your own number) before activating.

### Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). New templates need valid importable JSON, placeholder credentials only (never real secrets), and a doc covering purpose, setup, credentials, test steps, and safety notes.

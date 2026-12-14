# 02 — Paymob Payment Webhook to Invoice + Notification

**Template:** `templates/02-paymob-payment-webhook-to-invoice.json`
**Status:** Starter template — configure and test in Paymob test mode before any live use.
**Testing status:** Not tested against a live account and not yet imported into a real n8n instance — structurally validated only (JSON parses, node wiring checked, repo template validator passes). Test with your own accounts before production use.

## Purpose
Receive a Paymob transaction callback, normalize the payment data, create an invoice in your own system, and notify the customer on WhatsApp.

## Setup steps
1. Import the JSON into n8n.
2. In your Paymob dashboard (test integration first), set the transaction processed callback URL to this workflow's webhook URL.
3. Implement the HMAC verification in the **Verify And Normalize** code node following Paymob's current HMAC documentation exactly (field order matters). Read the HMAC secret from an n8n credential/environment variable — never paste it into the workflow. Only then set `hmacVerified: true` on success.
4. Point **Create Invoice (Your API)** at your invoicing endpoint and add its Header Auth credential.
5. Configure the WhatsApp send node (phone number ID + token credential).

## Required credentials / placeholders
- Paymob HMAC secret (kept outside the file).
- Your invoicing API URL + API key credential.
- WhatsApp Cloud API token + phone number ID.

## Test steps
1. Run a Paymob test-mode payment and confirm the callback arrives.
2. Confirm an invoice is created once, and replaying the same callback does not create a duplicate (idempotency key = `paymob-<transactionId>`).
3. Send a tampered payload and confirm it is rejected by your HMAC check (no invoice, still HTTP 200 so Paymob stops retrying as appropriate for your setup).

## Safety notes
- Do not trust callback amounts/status until HMAC verification passes.
- Callbacks can be retried or arrive out of order; keep invoice creation idempotent and reconcile against Paymob reports.
- Log transaction IDs, not card data. This template never handles card numbers.

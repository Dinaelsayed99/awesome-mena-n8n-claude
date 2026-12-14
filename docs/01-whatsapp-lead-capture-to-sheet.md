# 01 — WhatsApp Lead Capture to Google Sheet

**Template:** `templates/01-whatsapp-lead-capture-to-sheet.json`
**Status:** Starter template — configure and test with your own accounts before production use.
**Testing status:** Not tested against a live account and not yet imported into a real n8n instance — structurally validated only (JSON parses, node wiring checked, repo template validator passes). Test with your own accounts before production use.

## Purpose
Receive WhatsApp Cloud API messages, extract the sender's phone, name, and message, append them as a lead row in Google Sheets (swap for your CRM if preferred), and send a short Arabic acknowledgement.

## Setup steps
1. Import the JSON into n8n (Workflows → Import from file).
2. Create a Google Sheets credential and replace `REPLACE_ME_SPREADSHEET_ID` and the `Leads` sheet name; add header columns: `phone, name, message, source, received_at`.
3. Create a Header Auth credential for the WhatsApp Cloud API token and replace `REPLACE_ME_PHONE_NUMBER_ID` in the send node URL.
4. Copy the webhook production URL into your Meta app's WhatsApp webhook settings and subscribe to `messages`.
5. Handle Meta's GET verification challenge (`hub.mode` / `hub.verify_token` / `hub.challenge`) in a separate small workflow or your gateway — this template handles POST message events only.

## Required credentials / placeholders
- WhatsApp Cloud API access token (Header Auth credential, placeholder name in file).
- WhatsApp phone number ID (`REPLACE_ME_PHONE_NUMBER_ID`).
- Google Sheets OAuth credential + spreadsheet ID.

## Test steps
1. Use n8n's test webhook URL and send yourself a WhatsApp message from a test number.
2. Confirm a row appears in the sheet and the acknowledgement arrives.
3. Send an empty/status-only payload and confirm the workflow responds 200 without adding a row.

## Safety notes
- Never commit real tokens; credentials live in n8n, not in the JSON.
- Free-form WhatsApp replies only work inside the 24-hour customer-service window; outside it, use an approved template message.
- Get consent before marketing follow-ups and honor opt-outs; store only the lead data you need.

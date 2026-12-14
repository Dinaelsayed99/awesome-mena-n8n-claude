# 03 — Bosta Shipment Status WhatsApp Notifications

**Template:** `templates/03-bosta-shipment-status-notifications.json`
**Status:** Starter template — verify endpoints against Bosta's current API docs for your account, then test.
**Testing status:** Not tested against a live account and not yet imported into a real n8n instance — structurally validated only (JSON parses, node wiring checked, repo template validator passes). Test with your own accounts before production use.

## Purpose
Poll Bosta shipments hourly and send customers an Arabic WhatsApp update with their tracking number and status, logging each notification to Google Sheets.

## Setup steps
1. Import the JSON into n8n.
2. Add your Bosta API key as a Header Auth credential. Confirm the deliveries endpoint and response shape in Bosta's current documentation and adjust the **Get Shipments** URL/params and the **Pick Changed Shipments** field mapping if needed.
3. Add change detection for production: persist last-seen status per tracking number (sheet/DB) and only notify on changes — the starter code normalizes shipments but does not keep state between runs.
4. Configure the WhatsApp send node and the log sheet (`ShipmentLog` with `tracking_number, status, phone, notified_at`).

## Required credentials / placeholders
- Bosta API key (Header Auth credential).
- WhatsApp Cloud API token + phone number ID.
- Google Sheets credential + spreadsheet ID.

## Test steps
1. Run manually with test/limited shipments and check the normalized output items.
2. Send to your own number first; confirm the Arabic status text reads correctly.
3. Confirm the log row is appended and, once state is added, that unchanged shipments are not re-notified.

## Safety notes
- Respect Bosta API rate limits; hourly polling is a starting point, not a guarantee of fit.
- Only message customers about their own shipments; double-check phone-number mapping before enabling.
- Outside the 24-hour WhatsApp window, use an approved template message.

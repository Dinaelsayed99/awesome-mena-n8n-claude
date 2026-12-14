# 05 — COD Order Confirmation Reminder (WhatsApp)

**Template:** `templates/05-cod-confirmation-reminder.json`
**Status:** Starter template — adapt to your store API and test with your own orders/number first.
**Testing status:** Not tested against a live account and not yet imported into a real n8n instance — structurally validated only (JSON parses, node wiring checked, repo template validator passes). Test with your own accounts before production use.

## Purpose
Cash on delivery is common across MENA e-commerce, and unconfirmed COD orders waste shipping. This workflow checks every 30 minutes for COD orders still pending confirmation after 2 hours and sends the customer a WhatsApp message to confirm or cancel, logging each reminder.

## Setup steps
1. Import the JSON into n8n.
2. Point **Get Pending COD Orders** at your store API (WooCommerce, Shopify, Salla, or custom) and adjust query params and the field mapping in **Filter Unconfirmed Over 2h** to your order shape.
3. Configure the WhatsApp send node; outside the 24-hour window use an approved template with confirm/cancel quick replies.
4. Add reminder caps in production (e.g. max 2 reminders per order) using the log sheet or your store's order notes, and stop reminding once the customer replies.
5. Configure the log sheet (`CodReminders` with `order_id, phone, reminded_at`).

## Required credentials / placeholders
- Store API URL + API key credential.
- WhatsApp Cloud API token + phone number ID.
- Google Sheets credential + spreadsheet ID.

## Test steps
1. Create a test COD order older than 2 hours (or temporarily lower the cutoff) with your own phone number.
2. Run manually; confirm the WhatsApp message shows the right order ID/total and a log row is appended.
3. Confirm already-confirmed orders are excluded by your API filter.

## Safety notes
- Cap reminders and honor opt-outs; repeated messages can get your WhatsApp number restricted.
- Make sure phone numbers are in international format before sending.
- A reminder is not a confirmation: only mark orders confirmed on an explicit customer reply or your normal verification step.

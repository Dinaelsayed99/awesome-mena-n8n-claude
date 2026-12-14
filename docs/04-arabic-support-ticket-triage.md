# 04 — Arabic Support Ticket Triage

**Template:** `templates/04-arabic-support-ticket-triage.json`
**Status:** Starter template — tune the keyword rules to your business and test before production use.
**Testing status:** Not tested against a live account and not yet imported into a real n8n instance — structurally validated only (JSON parses, node wiring checked, repo template validator passes). Test with your own accounts before production use.

## Purpose
Accept support messages (Arabic or mixed Arabic/English) via webhook, classify them by keyword (billing, shipping, account, complaint, general), flag urgent ones, create a helpdesk ticket + team alert for urgent cases, and log the rest to Google Sheets.

## Setup steps
1. Import the JSON into n8n and point your contact form / helpdesk / messaging bridge at the webhook. Expected JSON: `{ "name": "...", "phone": "...", "email": "...", "message": "..." }`.
2. Edit the keyword lists in **Classify Arabic Ticket** for your products and dialect (Egyptian/Gulf/Levantine terms differ).
3. Point **Create Ticket** at your helpdesk API and **Alert Team** at your internal Slack/Telegram/webhook.
4. Configure the log sheet (`SupportTickets` with `contact, category, urgent, message, received_at`).

## Required credentials / placeholders
- Helpdesk API URL + API key credential.
- Team alert webhook URL.
- Google Sheets credential + spreadsheet ID.

## Test steps
1. POST sample messages: a billing question («عايز استرداد الفلوس»), a shipping delay, and an urgent complaint.
2. Confirm categories/urgency are assigned as expected and urgent ones create a ticket + alert.
3. Confirm non-urgent messages land in the sheet only.

## Safety notes
- Keyword triage is a routing aid, not a decision-maker; keep a human in the loop for refunds/complaints.
- Avoid sending sensitive customer data to team chat; link to the ticket instead.
- If you later add an LLM classifier, review its outputs on real tickets before auto-replying.

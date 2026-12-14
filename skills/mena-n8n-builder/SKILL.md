---
name: mena-n8n-builder
description: Build or review an n8n workflow template for a MENA provider (WhatsApp, Paymob, Bosta, Moyasar, Salla, COD commerce) so it imports cleanly and ships without secrets.
---

# Building a MENA n8n template

Use this when you are adding a template to this repository or adapting one for a specific business.

## 1. Start from the contract

Every template in this repo has the same contract:

- One JSON file in `templates/NN-slug.json` and one doc in `docs/NN-slug.md`, same slug.
- Workflow `name` starts with `MENA - `.
- Valid JSON with `name`, `nodes`, `connections`. Node names unique and readable.
- No credentials, tokens, phone numbers, spreadsheet IDs, or customer data. Use `REPLACE_ME...` and credential names with `id: null`.
- Honest status: if you did not test it against a live account, the doc says so.

Run `python3 scripts/validate_templates.py` before you call it done.

## 2. Check the provider before you build

Open the provider's official API docs and confirm, for the endpoints you use:

- the auth method (HMAC signature, bearer token, API key header)
- the exact event or status field names
- whether a create call accepts an idempotency key
- the sandbox or test mode, and what it does differently

Write down the docs URL and the date you checked them in the template doc. Provider APIs change; a template that cites its source is repairable, one that does not is not.

## 3. Design for the region

- Money: state the currency explicitly (EGP, SAR, AED) and whether amounts arrive in minor units.
- Arabic: keep user-facing copy in Arabic, keep docs in English, and remember right-to-left rendering in anything that produces a document.
- WhatsApp: the 24-hour customer service window and template-message rules decide whether a message can be sent at all. Say which case the template is in.
- COD: confirmation before dispatch is the norm, so a reminder template needs a stop condition (already confirmed, cancelled, delivered).
- Phone numbers: store E.164, never a local format.

## 4. Safety rules that are not optional

- Verify payment webhook signatures (HMAC) before trusting any field, and reject on mismatch.
- Use idempotency keys or a duplicate check on every create that costs money or messages a customer.
- Respect consent and opt-out for messaging. Do not message a number that has not opted in.
- Minimise data: carry only the fields the workflow needs.
- Prefer a clear failure (a stop node, an error workflow) over a silent partial write.

## 5. When reviewing someone else's template

Read the JSON, then the doc, then run the validator. Ask three questions: can it import, can it leak a secret, can it message or charge someone twice. If any answer is unclear, the pull request is not ready.

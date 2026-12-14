# Contributing to awesome-mena-n8n-claude

Thanks for helping MENA businesses automate with n8n and Claude. This repo collects **starter templates**: importable n8n workflows plus short setup docs, focused on tools and patterns common in the region (WhatsApp, Paymob, Bosta, COD commerce, Arabic-language support, Salla, Moyasar, and similar).

> Templates here are starting points, not production guarantees. Every template must be configured with the user's own credentials and tested before real use — and contributions should say so honestly.

## What to contribute

- A new n8n workflow template (`.json`) + its doc (`docs/<slug>.md`), or
- Improvements/fixes to an existing template or doc, or
- A Claude Code skill/prompt that pairs with a template (in the skills area, if present).

## Template requirements

1. **Importable JSON.** Export from n8n (or hand-write to the same shape). The file must be valid JSON with `name`, `nodes`, and `connections`. Give nodes clear names and a sensible left-to-right layout.
2. **No secrets, ever.** No API keys, tokens, HMAC secrets, phone numbers, spreadsheet IDs, or customer data. Use `REPLACE_ME...` placeholders and credential *names* only (credential `id` must be `null`). PRs containing secrets will be closed and the secret must be rotated by its owner.
3. **Honest status.** Mark the template as a starter template needing configuration/testing. Don't claim it works with a provider's live API unless you tested it, and say which API version/docs you followed.
4. **Safe defaults.** Webhooks that accept money/payment events must document signature/HMAC verification. Messaging templates must note consent, opt-out, rate limits, and WhatsApp's 24-hour window / template rules where relevant. Prefer idempotency keys on create operations.
5. **MENA relevance.** Explain the regional angle (e.g. COD, Arabic copy, local payment/shipping providers, EGP/SAR/AED handling) in the doc.

## Doc requirements (one per template)

Use this structure (see `docs/` for examples):

- **Purpose** — what it does, in 2–3 sentences.
- **Setup steps** — numbered, including every placeholder to replace.
- **Required credentials / placeholders** — list them; where to get them.
- **Test steps** — how to verify safely (test mode / own number / sample payload).
- **Safety notes** — secrets, consent, idempotency, rate limits, data minimization.

Arabic example copy is welcome; keep docs themselves in English (add Arabic summaries if you like).

## Naming

- Files: `templates/NN-short-slug.json` and `docs/NN-short-slug.md` with the same slug.
- Workflow `name`: `MENA - <Short Title>`.

## Pull request checklist

- [ ] JSON validates (`python3 -m json.tool templates/<file>.json` or `jq . <file>`).
- [ ] Imported into a clean n8n instance without errors.
- [ ] No secrets or personal data anywhere in the diff.
- [ ] Doc follows the structure above and lists every `REPLACE_ME` placeholder.
- [ ] Tested steps are described truthfully (what you ran, in test mode or live).

## Review process

Maintainers review for safety (secrets, consent, payment handling), honesty of claims, and doc completeness. Expect requested changes; small, focused PRs merge fastest. By contributing, you agree your contribution is licensed under the repository's license.

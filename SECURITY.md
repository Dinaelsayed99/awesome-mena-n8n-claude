# Security

## Reporting a problem

Do not open a public issue for a security problem. Open a private report through GitHub security advisories on this repository, or contact the maintainer listed in `README.md`.

## Secrets

This repository must never contain a real credential. If you find one:

1. Do not copy it into an issue, a pull request, or a chat.
2. Report it privately.
3. The owner of that credential must rotate it. Removing the commit is not enough.

## Templates that touch money or customers

Payment and messaging templates document signature or HMAC verification, consent and opt-out, idempotency keys, and rate limits. If a template does not, that is a bug worth reporting.

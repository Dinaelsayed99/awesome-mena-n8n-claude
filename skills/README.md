# Claude Code skills

Skills are small instruction packs an agent loads when it works on a MENA automation task. They are plain Markdown with YAML frontmatter, the same shape Claude Code uses.

| Skill | Use it when |
|-------|-------------|
| [mena-n8n-builder](mena-n8n-builder/SKILL.md) | Building or adapting an n8n workflow for a MENA provider, or reviewing a contributed template |

## Adding a skill

1. Create `skills/<skill-name>/SKILL.md`.
2. Frontmatter: `name`, `description` (when to use it, in one sentence).
3. Body: the steps, the provider facts you verified, and the safety rules. Say which API docs you checked and the date.
4. Keep it short enough to read in one pass. Link to `docs/` instead of repeating a template doc.

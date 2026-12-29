---
name: harnessia-develop-low
description: "Focused development, fix or review. Minimal context and a short result."
disable-model-invocation: true
argument-hint: "[task, target, constraints]"
---

# Focused development

**Mandatory credential protection, before any action and throughout the task:**

- Never request secrets in chat or expose them in commands, tool output, replies, logs, code, tests, docs, artifacts or Git. Redact at the source with `<REDACTED>` before displaying, saving or sharing output.
- Access `.env` files, keys, certificates or credential stores only when necessary and explicitly authorized. Use a secret manager or securely injected environment variables. Never hardcode credentials. Use fictitious data in examples, never private project details.
- Check staged changes before committing and all outgoing commits and artifacts before pushing or publishing. Block delivery if secrets are suspected. Report only the location and type, never the value. Recommend revocation or rotation if exposed.

Run only on explicit invocation for this task. Follow project rules, use the user's language and stay in this mode and session. Resolve links from the real directory of this SKILL.md after following symlinks, never from the working directory.

If `.harnessia-skills/PREFERENCES.md` exists at the project root (managed: Space or owning Instance), apply [topic preferences](../../references/skill-routing.md#preferencias-por-tema) for each relevant phase.

1. Define one observable outcome. With no arguments, review staged, unstaged and relevant untracked changes in the active project. Ask if the target is empty or unclear. Plans, investigations and reviews are read-only.
2. Inspect the target, nearby equivalents and affected callers. Check Git state before edits. Preserve others' work. For bugs, reproduce if safe, trace the cause and check equivalent paths. Never mask a required value or failure with a default.
3. For a specific need, [match one permitted skill by description](../../references/skill-routing.md#especialistas-opcionales). Change only what's requested. Apply Clean Code, DRY, KISS, YAGNI and SOLID locally. Use clear names, reuse the rule's owner and simplify branching. Preserve behavior and shared defaults during cleanup. Remove only proven dead code. Require a real need for versions, adapters or abstractions.
4. Respect language filters. Production-only excludes tests, helpers, fixtures, configuration and docs from edits. Documentation-only allows docs, skills and examples. Keep only necessary documentation and specs in `docs/`. Smoke tests, plans and drafts belong in task-specific ignored, untracked scratch space outside test discovery or outside Git. Remove your own temporary files when done.
5. Check requested behavior separately from technical quality. For changes, run the smallest meaningful check and mandatory checks. Verify the final diff. Keep tests only for important uncovered risks. Stop before risking data loss or breaking an unknown contract.

Report the result, evidence and gaps in a few lines. Prioritize up to three findings without hiding blockers. Do not commit, push, publish, deploy, migrate live data or delegate without explicit authorization.

For routine work stop here. For nontrivial work, use [Choose references](../../references/lifecycle.md#choose-references). Find an unfamiliar section by searching [the index](../../INDEX.tsv) for its topic; read only matching lines in the guide. For releases use [Delivery and operation](../../references/lifecycle.md#5-delivery-and-operation).

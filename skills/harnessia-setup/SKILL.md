---
name: harnessia-setup
description: Choose skill sources, models and reasoning by topic through a guided project interview.
disable-model-invocation: true
argument-hint: "[scope, topics or changes to existing preferences]"
---

Run only on explicit request. Interview the user in their language. Configure preferences, not installations or permissions. Resolve [the preference rules](../../references/skill-routing.md#preferencias-por-tema) from the real skill directory. With `--preview`, stop after showing the draft.

## Inspect before asking

Target only `.harnessia-skills/PREFERENCES.md` under the standalone project root or the owning Space root, even for linked checkouts. Use the owning Instance root only on explicit request for shared defaults. Ask when scope is ambiguous. Read project rules and, in a Space, inherited instructions and `SPACE.md` as constraints. Never edit them, the skill distribution or generated files.

Check the target directory and file before reading or writing. Reject symlinks, wrong file types and paths escaping the chosen root. Inspect relevant existing topics and defaults. If earlier preferences appear in maintained instructions, flag conflicts rather than silently copying or overriding them.

Inspect effective skill descriptions, provenance, manual triggers and project constraints. Distinguish selected skills from repositories merely registered or installed. Check only relevant finalists. Use client-reported model IDs and supported reasoning settings if visible. Do not query credentials, call candidate models, install anything or open unrelated repositories.

## Ask one question at a time

Summarize what is known. Recommend an answer with one reason, offer alternatives and wait. Reuse existing choices unless asked to revisit them. Accept partial setup, custom topics and inherited defaults.

1. Confirm scope and topics. Start with development and functional testing if relevant. Distinguish skill repositories from application code.
2. For each topic propose an ordered list of compatible sources. Ask which to combine, what each contributes and whether other eligible sources may fill gaps (`prefer`) or are excluded (`only`). Offer a specific skill for a narrow need. Mark missing selections as pending, never active. In a Space, refer changes in availability to its curator.
3. Recommend one verified model ID and reasoning setting per topic or shared default, with a reason. Favor a fast option for bounded work and stronger reasoning for uncertain contracts or failures. Explain known cost and privacy constraints. For each unknown or unsupported field recommend `inherit`. Never assume a model supports a variant.

## Confirm and save

Show the destination, whether it is shared, and the exact proposed changes using the [compact format](../../references/skill-routing.md#preferencias-por-tema). Walk through one matching task and one missing specialist. Ask for explicit approval. Cancellation, preview or silence means no writes.

After approval, recheck the destination and draft. Stop on concurrent changes or ambiguous sections. Only create the directory and file for a first nonempty save. Merge approved fields by topic and project; preserve other sections, notes and neighboring files. Skip unchanged writes. Never persist secrets, private URLs, machine paths or transcripts. Read back the result, check the diff and report active preferences, pending choices and any client action required. Do not switch models or start development.

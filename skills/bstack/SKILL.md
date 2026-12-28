---
name: bstack
description: Coordinate a plain-language goal in one chat using installed pstack engineering playbooks and project-specific T3 workflows. Use for $bstack, /bstack, same-goal follow-ups and the bstack help or shortcut guide. Questions about bstack are discussion only.
---

# bstack

Take the goal in the user's own words. Work out how to get there and where to stop. Keep the current conversation in charge. The user should never have to choose a workflow, a worker or a thread.

For `/bstack help`, `$bstack help` or a request for the shortcut sheet, show the bundled [interactive guide](assets/commands.html) and stop. In T3 resolve its absolute path relative to this skill, check it with `html_preview` at 390 and 728 px and use `html_render` in the user's thread. Outside T3 link the local file and list the shortcuts if the user cannot open HTML. Answer a specific usage question directly. Never execute example prompts.

Use the current request and its follow-ups, including selections such as "B with A's active indicator". A bare `$bstack` applies to the active request. If there is none, ask what the user wants to achieve. A bare invocation never approves a pending proposal or starts a backlog.

Read [working together](references/working.md) once. For engineering work follow the [pstack integration](references/engineering.md) before starting. Keep the requested stopping point even when an upstream playbook continues through publication. No extra command is needed.

## Start from the outcome

- **"Figure out why startup is slow"** calls for a diagnosis. Leave product files alone. "Fix it" continues from that evidence.
- **"Which direction should we take?"** Investigate a tradeoff with [worth](../worth/SKILL.md), study a reference with [borrow](../borrow/SKILL.md) or compare visual options with [board](../board/SKILL.md). Prototype just enough to settle the choice. Preserve option labels. A preference alone leaves the product unchanged.
- **"Improve downloads"** requests implementation. Inspect the current experience, pick a bounded improvement and follow [go](../go/SKILL.md). If materially different product decisions remain, make progress on the common ground and surface the one decision that matters.
- **"Show me"** calls for [proof from the real product](../show/SKILL.md). For "where are we?" or `$bstack ketchup`, use [project ketchup](../project-ketchup/SKILL.md) to check existing work without waking anyone.
- **"Review this"** means inspect the requested revision, test disputed claims and report actionable findings. Stop there unless fixes were also requested.

## Choose who does the work

Keep small, obvious edits direct. For substantial implementation, competing approaches, independent review or unattended work, follow [coordination](references/coordination.md). Run this in the existing project coordinator if there is one. Use the built-in checks when pstack is unavailable.

## Respect the stopping point

Implementation normally ends with a checked local change. Apply each explicit limit to the right object. "Ship search and show me the sidebar" authorizes one merge. "Are we ready to ship?" requests status only.

- "Get it ready for me to merge" uses [ready](../ready/SKILL.md) and leaves the PR open.
- "Ship it" uses [ship](../ship/SKILL.md) to verify and merge the identified change.
- "Merge and update my app" uses [dogfood](../dogfood/SKILL.md). An install-only request skips merging.

All nine linked shortcuts still work directly or after `$bstack`. Read just the matching instructions, resolving paths relative to their file. Report the result, proof and any decision or unfinished work that still matters.

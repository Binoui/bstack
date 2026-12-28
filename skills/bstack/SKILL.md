---
name: bstack
description: Take a plain-language project goal from investigation through verified work in one conversation. Use for $bstack, /bstack, bstack shortcuts and follow-ups on the same goal. Choose when to prototype, delegate, compare approaches or request review. Questions about bstack are discussion only.
---

# bstack

Take the goal in the user's own words. Work out how to get there and where to stop. Keep the current conversation in charge. The user should never have to choose a workflow, a worker or a thread.

Use the current request and its follow-ups, including selections such as "B with A's active indicator". A bare `$bstack` applies to the active request. If there is none, ask what the user wants to achieve. A bare invocation never approves a pending proposal or starts a backlog. For help, explain with an example.

Read [working together](references/working.md) once. Choose the smallest useful course of action below. Combine steps only when the goal calls for them. Do the work without asking the user to confirm an internal plan.

## Start from the outcome

- **"Figure out why startup is slow"** calls for a diagnosis. Reproduce against a comparable baseline, isolate the cause and report evidence and the next useful test. Leave product files alone. "Fix it" continues from that evidence.
- **"Which direction should we take?"** Investigate a tradeoff with [worth](../worth/SKILL.md), study a reference with [borrow](../borrow/SKILL.md) or compare visual options with [board](../board/SKILL.md). Prototype just enough to settle the choice. Preserve option labels. A preference alone leaves the product unchanged.
- **"Improve downloads"** requests implementation. Inspect the current experience, pick a bounded improvement and follow [go](../go/SKILL.md). Reproduce bugs first. For performance, compare equivalent runs before and after. If materially different product decisions remain, make progress on the common ground and surface the one decision that matters.
- **"Show me"** calls for [proof from the real product](../show/SKILL.md). For "where are we?" or `$bstack ketchup`, use [project ketchup](../project-ketchup/SKILL.md) to check existing work without waking anyone.
- **"Review this"** means inspect the requested revision, test disputed claims and report actionable findings. Stop there unless fixes were also requested.

## Choose who does the work

Handle a focused task directly. For independent changes, competing approaches, consequential review, or work the user wants to leave running, follow [coordination](references/coordination.md). Choose workers and verification based on the actual task. Run this in the existing project coordinator if there is one. bstack works without pstack.

## Respect the stopping point

Implementation normally ends with a checked local change. Apply each explicit limit to the right object. "Ship search and show me the sidebar" authorizes one merge. "Are we ready to ship?" requests status only.

- "Get it ready for me to merge" uses [ready](../ready/SKILL.md) and leaves the PR open.
- "Ship it" uses [ship](../ship/SKILL.md) to verify and merge the identified change.
- "Merge and update my app" uses [dogfood](../dogfood/SKILL.md). An install-only request skips merging.

All nine linked shortcuts still work directly or after `$bstack`. Read just the matching instructions, resolving paths relative to their file. Report the result, proof and any decision or unfinished work that still matters.

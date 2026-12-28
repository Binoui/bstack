# bstack

Give [`$bstack`](skills/bstack/SKILL.md) a goal in the conversation where you want the answer. bstack uses the pstack playbooks installed on that machine for engineering work. It keeps your project memory, T3 workers and delivery choices in one place.

> $bstack figure out why startup got slower

The agent investigates and reports evidence. Follow up with "fix it, keep it local" to get a tested change. Follow up with "get it ready for me to merge" to open a PR and leave it open. A bare `$bstack` uses the active request or asks for a goal.

> $bstack I'm going to bed. Take care of the remaining import bugs on Alfred. I'll merge them myself.

The [coordinator](skills/bstack/references/coordination.md) checks which items are already owned, keeps related changes together and assigns independent work to isolated workers where supported. It checks the results and reports back in this conversation. The host supplies subagents, remote access and completion events. A host without those capabilities can still work through local tasks in order.

## Optional shortcuts

| Try this | What you get |
| --- | --- |
| [`$worth`](skills/worth/SKILL.md) Would this new engine help us? | A recommendation, tradeoffs and the smallest useful trial. |
| [`$borrow`](skills/borrow/SKILL.md) Look at how that browser handles downloads. | Ranked ideas, evidence and local integration points. |
| [`$board`](skills/board/SKILL.md) Show three ways to switch trees. | Comparable visual directions, labelled for follow-ups. |
| [`$go`](skills/go/SKILL.md) B with A's active indicator. | A tested local change. |
| [`$show`](skills/show/SKILL.md) How does that look from the game camera? | Evidence from the actual result. |
| [`$project-ketchup`](skills/project-ketchup/SKILL.md) What's waiting on me? | A read-only briefing across the project. |
| [`$ready`](skills/ready/SKILL.md) Get this fix ready for me to merge. | An open PR with checks and review handled. |
| [`$ship`](skills/ship/SKILL.md) Merge this PR when it passes. | A verified merge of the identified change. |
| [`$dogfood`](skills/dogfood/SKILL.md) Merge it and rebuild my app. | A verified merge and local installation on the designated machine. |

All nine names also work after `$bstack`, including `$bstack ketchup` for the whole project. If pstack is installed, its `$ketchup` covers one chat. In [T3's composer](https://t3.codes/docs/composer), type `$` for the provider's skills or use the slash menu when enabled. In Claude Code use `/bstack` followed by the goal.

“Are we ready to ship?” gets a status report. “Go” approves a clear proposal. “Install yesterday's build” skips merging. Skills guide the agent. Repository rules, provider permissions and branch protection still apply. No command schedules background work, publishes a release or changes other projects as a side effect.

## Install on the machine that runs the agents

Use Python 3.10+ and a stable checkout. The installer links the ten directories under `skills/` into `~/.agents/skills`. It refuses conflicts before installing. It links directly to the checkout, so changes there affect future sessions. Keep private work in a separate worktree until reviewed.

```sh
./bstack install
./bstack doctor
```

Codex uses the shared directory. If Claude's personal skills directory already points there, one installation covers both. Otherwise run `./bstack install --skills-dir "$HOME/.claude/skills"` as well. Check the skill picker in a fresh session. The installer leaves provider settings, project files and pstack alone.

Run `./bstack uninstall` to remove links pointing to this checkout. Repeat with the same `--skills-dir` for any other destination. Uninstall before moving the checkout.

## What stays local

- The [shared rules](skills/bstack/references/working.md) cover ownership and verification. The [delivery checks](skills/bstack/references/delivery.md) cover PRs. Keep each project's own verification and installation instructions in its repository.
- The [coordinator template](templates/coordinator.md) is optional. Existing coordinators can call bstack directly. Keep live notes, thread identifiers and current tasks outside Git.

## How bstack uses pstack

Keep pstack installed under `~/.agents/skills` on each machine that does engineering work. Use `$bstack` on its own. The [engineering guide](skills/bstack/references/engineering.md) selects the live poteto-mode playbook and relevant principles. For example, a bug fix uses the upstream reproduction and verification steps. The default stopping point stays a tested local change, even when the upstream procedure ends with opening a PR.

For substantial features the coordinator compares competing designs, delegates implementation and inspects the result. PR readiness and merging require independent verification on the current revision. On a stalled assignment it preserves useful work, retries by cause and replans after two failed retries. Host tools and permissions govern delegation and access to specialist skills.

The installer leaves pstack and its model settings untouched. If a guide is missing, the agent can use bstack's built-in checks, disclose the gap and leave any unmet review requirement open. Keep using the shortcuts for visual decisions and project status even on machines without pstack.

- `./bstack doctor` checks bstack's own links and reports which referenced pstack guides are available. Missing upstream guides are advisory.
- `./bstack doctor --pstack` also requires the guides and compares the live configuration and skill files in `~/.agents` with the [T3 adapter](config/pstack-t3.md), [role map](config/pstack-models.json) and [skill fingerprints](config/pstack.lock.json). Intentional per-machine model differences can make this strict comparison fail.
- `./bstack models` prints the baseline roles and `./bstack fingerprints` prints the live fingerprints. Neither writes configuration.

## Verification

Run `python3 -m unittest discover -s tests -v`. The tests use disposable homes. They exercise installation, collisions, removal, routing links, guide availability and configuration checks. For a behavioral check, add a distinctive test case to a disposable copy of a pstack playbook and confirm a fresh agent uses it on a fixture. Use simulated PRs for delivery tests.

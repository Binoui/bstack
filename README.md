# bstack

Give [`$bstack`](skills/bstack/SKILL.md) a goal in the conversation where you want the answer. It works without a separate pstack install.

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

## Optional pstack integration

Keep pstack installed if you use `$poteto-mode` or its specialist skills such as `$arena`, `$swarm` and `$interrogate`. bstack can use these when available and permitted. One coordinator stays in charge. The installer never downloads pstack or changes the host's model choices.

`./bstack doctor` checks the ten bstack links. Use `./bstack doctor --pstack` to also compare the live configuration and skill files in `~/.agents` with the [T3 adapter](config/pstack-t3.md), [role map](config/pstack-models.json) and [skill fingerprints](config/pstack.lock.json). This stricter check exits nonzero for missing or different pstack files, including intentional per-machine choices. `./bstack models` prints the baseline roles and `./bstack fingerprints` prints the live fingerprints. Neither writes configuration.

## Verification

Run `python3 -m unittest discover -s tests -v`. The tests use disposable homes. They exercise installation, collisions, removal, routing links and configuration checks. For a behavioral check, use hypothetical examples in a read-only session. Never test shipping against a live PR just to check the wording.

# bstack

Personal workflows for T3 Code, shared between projects. Ask in plain language or pick a skill. Start with `$bstack ketchup`, then try `$board` on something you want to change.

## Commands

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

The [bstack entry point](skills/bstack/SKILL.md) accepts all nine names, including `$bstack ketchup`. The short name `$ketchup` belongs to pstack and covers one chat. In [T3's composer](https://t3.codes/docs/composer), type `$` for the provider's skills or use the slash menu when enabled. Claude Code also accepts `/bstack ketchup`.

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

- The [shared rules](skills/bstack/references/working.md) cover ownership, model choices and verification. The [delivery checks](skills/bstack/references/delivery.md) cover PRs. Keep each project's own verification and installation instructions in its repository.
- The [coordinator template](templates/coordinator.md) is optional. Existing coordinators can call bstack directly. Keep live notes, thread identifiers and current tasks outside Git.
- The [T3 adapter](config/pstack-t3.md) and [role map](config/pstack-models.json) are a versioned baseline of the existing setup. The home directory in the adapter is abbreviated. Agents use the live files on each host. `./bstack models` prints the expected role lines. Check local provider availability before delegating.
- [pstack.lock.json](config/pstack.lock.json) records fingerprints of ten installed pstack skill trees, including their supporting files. This detects drift. It does not fetch or restore upstream code. `./bstack doctor` reports missing links and configuration differences, including an absent optional pstack installation. `./bstack fingerprints` prints the current values for review. Review changes before updating the baseline.

## Verification

Run `python3 -m unittest discover -s tests -v`. The tests use disposable homes. They exercise installation, collisions, removal, routing links and configuration checks. For a behavioral check, use hypothetical examples in a read-only session. Never test shipping against a live PR just to check the wording.

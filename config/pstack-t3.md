# Pstack in T3 Code

Apply this when running a pstack skill (`poteto-mode`, `how`, `why`, `interrogate`, `arena`, `swarm`, `reflect`, `architect`, `setup-pstack`, and the rest) through Antigravity, Claude Code, or Codex in T3 Code. It takes precedence over upstream Cursor examples of model names, configuration paths, and subagent types. The checkout's `AGENTS.md` and the user's approval boundaries still apply.

pstack lives in `~/.agents/skills/` (symlinked into `~/.claude/skills/` and `~/.gemini/config/skills/`). Bundled skills live at `~/.agents/skills/<name>/SKILL.md`. Update with `npx skills update -g`.

## Models and child tasks

1. Read `~/.agents/pstack-models.json` for the budget, `providerInstanceId`, model ID, and `target.options`. Its sibling `~/.agents/pstack-models.md` is a readable summary; when `setup-pstack` updates models, write both files.
2. Call `orchestrator_capabilities` once per distinct model you are about to delegate to, with `search` set to that model ID. A call without `search` returns empty `models` arrays and is not evidence that a model is missing. Reuse the result for later spawns unless a `delegate_task` call fails.
3. A role's configured effort is its starting level, not a floor. Lowering effort for routine or mechanical spawns per `poteto-mode` ("Match the model to the job") is allowed; never silently switch to another model or drop a configured panel seat without reporting it first. In Antigravity, do not leave `invoke_subagent` on `Model: "inherit"` for routine read-only research or mechanical audits when the parent runs on `high`; pass `Model: "flash"` or delegate with `code-light`.
4. Resolve `inherit-parent` or `auto` from the current capability result (`inheritedProviderInstanceId`, `inheritedModel`, `inheritedOptions`). Never assume a configured role is `inherit-parent` after context compaction; reread `~/.agents/pstack-models.json`.
5. Use `isolation: "worktree"` for code-writing delegated children so parallel branches do not collide. Worktrees start from committed content and exclude uncommitted edits, so commit any shared scaffold before fanning out.
6. Translate Cursor workflow roles instead of passing them as native subagent types. For `poteto-agent`, start the child prompt with `poteto-mode`'s fallback line and `~/.agents/skills/poteto-mode/SKILL.md`. For `comment-sicko`, point to `~/.agents/skills/no-comments/references/comment-sicko.md`.

## Context discipline and visuals

- Keep parent orchestrator threads bounded. Split multi-PR programs at phase boundaries (roughly 2 to 3 PRs per thread), delegate screenshot-heavy verification to disposable children that return a compact verdict and file paths, and avoid long `grep` or test loops in the parent.
- Do not run two task coordinators (such as `bmad-*` and `poteto-mode`) independently over the same work. Project verification skills keep their contracts.
- A child's `html_render` displays only in the child thread. Children write visual boards as `.html` files and return the absolute path; the parent runs `html_preview` then `html_render`.

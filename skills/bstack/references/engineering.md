# Engineering with pstack

Use the installed pstack playbooks as the default engineering method. bstack owns the user's goal, T3 coordination, machine, project rules and stopping point. Keep the same coordinator throughout.

## Before opening a playbook

1. Identify the requested outcome for each change. Carry those limits into every worker brief. Reading a playbook cannot authorize edits on a diagnosis, publication on a local task, merging on a ready request, installation after a merge, or work on unrelated discoveries. Ignore upstream instructions that would expand those limits, including automatic "Opening a PR" steps.
2. In T3 read the live `~/.agents/pstack-t3.md` first, then `~/.agents/pstack-models.md` and `~/.agents/pstack-models.json` when present. Use the host's provider rules, tools and permissions. Never substitute the comparison files in bstack's config directory.
3. Resolve the paths below from `~/.agents/skills/` on the executing machine. Use the Principles, Subagents and Harness guidance from `poteto-mode/SKILL.md` as applicable. Read the actual matching playbook and follow its engineering steps. Load only relevant supporting files, once per task. Never launch a second coordinator or import blanket autonomy, Cursor-specific commands, polling or automatic publishing. In T3 use its PR tools and completion events. Keep project checkouts, private test profiles and the user's existing changes safe.
4. Respect host restrictions on skill use, including explicit-only invocations. If a guide is missing or unavailable, use the other available guides and the local checks below. Mention any material reduction in verification. Never install, enable or reconfigure pstack as a side effect. A missing required review remains outstanding.

## Choose the playbook by the requested result

| Goal | Read under `poteto-mode/playbooks/` | Evidence to bring back |
| --- | --- | --- |
| Explain or diagnose | `investigation.md`, `runtime-forensics.md` for live symptoms, or `trace-forensics.md` for a captured trace | Locate the cause with a trace or a distinguishing experiment. Separate observation from inference. Stop at diagnosis. |
| Add behavior | `feature.md` | Compare designs for substantial features before coding. Identify ownership, shared state and independent pieces. Exercise the result in the real product. |
| Fix a defect | `bug-fix.md` | Reproduce on the affected surface, eliminate competing causes and rerun the original repro. Capture a failing regression test first when cheap. |
| Make something faster | `perf-issue.md` or `hillclimb.md` for sustained optimization | Apply `benchmark-checklist/SKILL.md`. Trace the bottleneck, verify equivalent output and compare repeated like-for-like runs. Report variability and inconclusive results. |
| Restructure code | `refactoring.md` | Pin existing behavior before editing. Check equivalence after each step and remove obsolete paths once callers move. |
| Work unattended | `autonomous-run.md` for one exit condition. For multi-stage work use `orchestrate.md` where installed, otherwise `figure-it-out/SKILL.md` under the skills root. | Combine with the applicable work playbook. Track owners, proofs, retries and blockers in the [private handoff](coordination.md). |
| Prepare or land PRs | `opening-a-pr.md` for requested publication, `babysit.md` for active PR care, `shipping.md` for requested merges | Apply [delivery checks](delivery.md) throughout. Check each revision independently. A status question stays read-only. |

For a different technical task, consult the Playbooks index in the installed mode. Return to this choice when the goal changes, such as diagnosis followed by "fix it". A change in scale can add coordination without changing the delivery limit.

## Apply the engineering principles

Read the relevant principle files under the same skills root when they affect a decision. For new state, use `principle-model-the-domain/SKILL.md` to decide what owns it and which invalid combinations to exclude. For a growing change, use `principle-subtract-before-you-add/SKILL.md` and `principle-minimize-reader-load/SKILL.md` to remove unnecessary machinery. For fixes and proof, use `principle-fix-root-causes/SKILL.md` and `principle-prove-it-works/SKILL.md`. Explain consequential choices briefly.

For substantial designs use `architect/SKILL.md` with `arena/SKILL.md` to compare at least two structurally different options against the same constraints. Use `swarm/SKILL.md` for parallel coverage. For contested designs or adversarial review use `interrogate/SKILL.md` to seek reproducible counterexamples. Follow [coordination](coordination.md) for workers and verification. When a specialist is unavailable, perform the corresponding analysis directly within the permitted scope and identify any missing independence.

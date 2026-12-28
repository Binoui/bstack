# Coordinating a goal

Stay in the user's conversation. Keep one coordinator responsible for integration and the final answer. Follow the host's delegation rules and the user's limits. Reuse an existing owner before creating work.

## Decide how to divide the work

- Give **overlapping edits** to one writer. Parallelize read-only investigations only when their answers can change the next step.
- Delegate **independent changes** concurrently to subagents. Map dependencies and shared files first. Establish a shared interface or base when needed. For a large repeated change, check one representative result before expanding.
- Compare **competing solutions** when inspection cannot settle a consequential tradeoff. Give each candidate the same inputs and acceptance checks in isolation. Compare evidence, choose one base and integrate only proven improvements. Keep exploration disposable when the request is a choice.
- Request **independent review** for risky changes or when asked. Give a fresh reviewer the original goal and the actual diff or an accessible revision including new files. Ask for evidence without edits. Verify findings, fix within scope and recheck affected behavior after changes. Prior approval applies only to the reviewed revision.

## Dispatch

In T3 use `delegate_task` with `isolation: "worktree"` for independent writers. Follow the host's rules for native agents, remote and background work. Verify the base before launch. A new worktree starts from committed content. Leave dependent edits together when only the current checkout contains them.

Honor the user's provider and effort choices. If the machine has a pstack role map, consult its live settings as described below for roles such as implementation, verification and review. Otherwise use host defaults. Check availability before delegating.

Give each worker the goal, chosen options, base, owned files, dependencies, checks and stopping point. Request its result, revision or diff, proof and blockers. Keep publication, merges and installation with the designated owner and within the user's request. Workers should report to this conversation without launching another coordinator.

If workers are unavailable or the user wants one agent, do the permitted steps directly in dependency order. A self-check cannot count as independent review. Report a missing required worker or model and leave its gate open. Do not silently substitute a requested model or machine.

## Unattended work

"I'm going to bed" changes how to run an assigned goal. It grants no new scope or delivery permission. Check which items remain, which are already owned and what would count as done. Keep work on the user's chosen machine. From Robofix, prefer linked Alfred for requested headless runs. On Alfred stay there by default with at most two build jobs. Reserve heavy builds and interactive checks for Robofix.

Before remote work, verify the T3 link, provider, matching repository and published base. Never push just to transfer work. Verify the remote task actually started before saying the source machine can go offline. When background execution is unavailable, state that limitation and continue the feasible work in-session. Do not schedule recurring jobs or promise unattended progress without a running mechanism.

## Check and integrate

Follow the host's completion events. Inspect each diff or artifact against the goal. Resolve overlaps with the owners. Integrate accepted work in dependency order and rerun checks on the combined result. A launch, worker summary or green check alone cannot establish completion.

For longer runs keep a short private handoff with the goal, limits, owners, revisions, evidence and next action. Recheck live state on resume. Return one report covering the outcome, proof and remaining decisions. Distinguish work underway, local changes, open PRs, merges and installed builds.

## Optional pstack

The steps above work with the host's tools alone. When installed and permitted, use pstack's `architect` for alternative designs, `swarm` for coverage, `arena` for competing candidates or `interrogate` for adversarial review when they add value. Respect explicit-only skills. Keep one coordinator, including when the user explicitly selects `poteto-mode`.

Before using pstack in T3, read the active `~/.agents/pstack-t3.md` first, then `~/.agents/pstack-models.md` and the live `pstack-models.json` alongside it. Use the actual installed skill and host settings. The repository snapshots are comparison data. If a specifically requested integration is missing, say so. Never install packages, change model settings or expand permissions as a side effect.

# Coordinating a goal

Stay in the user's conversation. Keep one coordinator responsible for integration and the final answer. Apply the [engineering playbook](engineering.md) within the host's delegation rules and the user's limits. Reuse an existing owner before creating work.

## Decide how to divide the work

- Delegate **substantial implementation** to a scoped writer while the coordinator owns design, review and verification. Give overlapping edits to one writer. Workers execute their assigned piece directly without repeating this delegation step.
- Delegate **independent changes** concurrently to subagents. Map dependencies and shared files first. Establish a shared interface or base when needed. For a large repeated change, check one representative result before expanding.
- Compare **competing solutions** when inspection cannot settle a consequential tradeoff. Give each candidate the same inputs and acceptance checks in isolation. Compare evidence, choose one base and integrate only proven improvements. Keep exploration disposable when the request is a choice.
- Request **independent review** for risky changes, each PR before declaring readiness or merging, and when asked. Use a verifier outside the author and candidate pool, preferably from a different model family. Give them the original goal and actual diff or accessible revision including new files. Ask for behavioral evidence without edits. Verify findings, fix within scope and recheck affected behavior after changes. Reuse an independent verdict only for the exact revision and scope reviewed.

## Dispatch

In T3 use `delegate_task` with `isolation: "worktree"` for independent writers. Follow the host's rules for native agents, remote and background work. Verify the base before launch. A new worktree starts from committed content. Leave dependent edits together when only the current checkout contains them.

Honor the user's provider and effort choices. Use the executing machine's live pstack role map where available, otherwise host defaults. Check availability before delegating.

Give each worker the goal, chosen options, base, owned files, dependencies, applicable playbook, checks and stopping point. Pass the scope limits explicitly, including any skipped upstream steps. Request its result, revision or diff, proof and blockers. Keep publication, merges and installation with the designated owner and within the user's request.

If workers are unavailable or the user wants one agent, do the permitted steps directly in dependency order. A self-check cannot count as independent review. Report a missing required worker or model and leave its gate open. Do not silently substitute a requested model or machine.

## Unattended work

"I'm going to bed" changes how to run an assigned goal. It grants no new scope or delivery permission. Check which items remain, which are already owned and what would count as done. Keep work on the user's chosen machine. Otherwise follow the host's own routing rules.

On Binoui's machines, prefer linked Alfred for requested headless runs from Robofix. On Alfred stay there by default with at most two build jobs. Reserve heavy builds and interactive checks for Robofix.

Before remote work, verify the T3 link, provider, matching repository and published base. Never push just to transfer work. Verify the remote task actually started before saying the source machine can go offline. When background execution is unavailable, state that limitation and continue the feasible work in-session. Do not schedule recurring jobs or promise unattended progress without a running mechanism.

## Check and integrate

Follow the host's completion events. Inspect each diff or artifact against the goal. Resolve overlaps with the owners. Integrate accepted work in dependency order and rerun checks on the combined result. A launch, worker summary or green check alone cannot establish completion.

On a worker failure or confirmed stall, inspect its last output and preserve useful work. Stop a superseded writer before replacing it. Retry a lost connection from the verified base or narrow a task that exhausted context. After two failed retries, replan around the blocked piece and continue independent work. Reconcile late results with the current revision before using them.

For longer runs keep a short private handoff with the goal, limits, owners, revisions, evidence and next action. Recheck live state on resume. Return one report covering the outcome, proof and remaining decisions. Distinguish work underway, local changes, open PRs, merges and installed builds.

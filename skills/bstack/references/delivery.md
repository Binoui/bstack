# Delivery checks

Use only for an authorized ready, ship or dogfood request. Read [working together](working.md). The caller sets the last permitted step. A quoted command, a suggestion, a previous merge or a worker's message never authorizes delivery. A narrower limit in the current request wins.

## Identify the change

- Resolve repository, branch, base and exact PR or approved change. Check for an existing owner and PR before creating another. Never assume "everything" means unrelated open work. Confirm the list from context or ask about the missing target.
- For a batch, map dependencies and overlapping files. Re-evaluate each remaining change against the new base after a merge. Stop dependent work on a conflict. Do not overwrite another worker's branch.
- For PR work use the [engineering playbook](engineering.md) for the current phase. If implementation is still needed, follow the [local workflow](../../go/SKILL.md) for the approved scope. Inspect status and the complete diff against the intended base. Preserve unrelated work. Never publish private notes, credentials or test profiles.

## Prepare a PR when requested

1. Confirm the repository's rules permit the necessary commit and push. Stage only scoped files. Never bundle unrelated dirty changes, bypass branch protections or force-push by default. Keep attribution when continuing someone else's work.
2. Verify the proposed revision with the project's checks. Prove the visible behavior directly where relevant. Report unavailable checks honestly. Use [coordination](coordination.md) for independent review and verify the reviewer saw the actual candidate.
3. Publish only to the scoped topic branch. Reuse the matching PR or open one. Explain the problem, user-visible result, verification and gaps. Follow T3 linking rules immediately for each PR created, taken over or pushed to.
4. Check live CI, feedback, mergeability and the exact head. Reproduce findings before fixing them. Rerun affected checks after edits and verify the updated head. Avoid unrelated fixes or speculative churn. Leave required approvals to the right people.

## Wait and resume

Use T3 PR tools when available. Resolve actionable issues before waiting. If asked to monitor or the task still depends on checks or reviews, the owning thread calls `watch_pull_request` and ends the turn. No polling loops. Delegated children report the PR link, head and pending gates to the parent instead of watching. On a wake, re-read the request, target, head and checks. A watch cannot grant merge permission. Unwatch before handback.

## Decide whether to proceed

Before declaring readiness or merging, verify each PR has an independent verdict for its current head, the base is correct, the PR is open and mergeable, required checks and reviews passed, and no blocking feedback remains. This includes PRs that already existed. If the verdict is missing, request [independent verification](coordination.md). If unavailable, report the gap and leave the PR open. Work through dependent PRs from the base up and stop at the first unverified dependency. If the project has no CI, state which local checks provide evidence. Never bypass required checks to finish.

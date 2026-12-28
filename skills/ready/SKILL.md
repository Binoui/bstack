---
name: ready
description: Prepare an approved change for the user to merge and leave its PR open. Use for /ready, bstack ready or a clear request for a merge-ready PR. "Is it ready?" asks for status only.
---

# Ready

Read [delivery checks](../bstack/references/delivery.md). Identify the change and prepare its PR. Preparing a PR includes a scoped commit and push when permitted. A readiness question only inspects the current facts.

Before writing, check whether auto-merge or a merge queue could land the change. If the PR could merge without the user, flag it and resolve that conflict before changing the affected PR or its dependents. Continue independent work. Do not silently change queue settings or mark a PR as a draft.

Handle checks and review through the latest head. Leave the PR open for the user. Do not merge, enqueue, enable auto-merge, install or release. Report the PR link, verified revision, meaningful evidence and any remaining decision. Distinguish "PR opened" from "ready to merge."

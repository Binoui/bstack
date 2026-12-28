---
name: go
description: Implement and verify a bounded local change approved in bstack. Use for /go, bstack go or an explicit selection to build a proposed option. Exclude the Go language, discussion and vague encouragement.
---

# Go

Read [working together](../bstack/references/working.md). A bare "go" approves one unambiguous proposal. If multiple options remain, ask which one before writing. A question about a plan gives no approval. Preserve choices like "2, 4 and 5" or "B with A's active indicator."

1. Follow the matching [engineering playbook](../bstack/references/engineering.md). Identify the affected behavior, baseline and one observable acceptance check. Reuse earlier decisions and existing owners.
2. Implement the smallest complete change. Keep scope tight. For a delegated task include the exact stopping point and require a report of files, branch, revision when committed, checks and gaps. Inspect and integrate results before claiming completion.
3. Apply the project's required checks. Exercise the changed behavior in the actual app when relevant and available. Inspect the final diff for unrelated edits. Use the [show workflow](../show/SKILL.md) when the outcome depends on appearance or motion.
4. Stop with the tested local result. Respect project commit rules. This command alone does not request a push, PR, merge, app replacement or release. If a separate action was expressly requested, carry its limits forward. State what changed, how to try it and what remains uncertain.

---
name: ship
description: Merge a clearly identified change after verification. Use for an explicit /ship or bstack ship instruction or an unambiguous request to merge. Exclude questions, draft plans, releases and deployments.
---

# Ship

Read [delivery checks](../bstack/references/delivery.md). A direct command to ship the identified change means merge it through the repository's usual PR process. A question like "can we ship yet?" requests a report. When authorization or scope is unclear, stop before publishing or merging.

- If already merged, verify what landed and report it. Do not recreate the PR. If closed without merging, investigate before reopening.
- Prepare the approved change if necessary. Check the live merge gate again immediately before merging. Use the expected head guard when the host supports it. If the head or base changes, inspect the difference and repeat affected checks. Never merge by branch name alone.
- Merge only the approved PR with the repository's normal method. If queued, follow the host's watch instructions. Verify the merged state, target and resulting revision from the forge. An accepted merge request is not proof of a completed merge.
- Return the PR link, result and revision. Leave builds, deployments, release publishing, branch cleanup and app installation to separate requests.

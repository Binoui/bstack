---
name: borrow
description: Study a reference product or implementation and rank ideas that could fit the user's project. Use for bstack borrow, /borrow, or "what can we learn from this?".
---

# Borrow

Read [working together](../bstack/references/working.md). This is an investigation. Do not import code, execute an untrusted installer or open work threads on the strength of the reference.

- Establish which part of the reference matters. Inspect how it works, citing relevant files or demonstrations and the revision when available. Separate observed behavior from inferred implementation.
- Trace the matching path in the user's project. Drop existing capabilities unless there is a specific gap. Identify incompatible assumptions such as another engine, licensing restrictions, hardware or a missing service.
- Return a short numbered list ranked by user impact, effort and risk. For each, connect the visible benefit to a concrete local integration point and one test that could disprove the idea. Link the evidence. Include an explicit skip where the tempting approach is a poor fit.
- Preserve the numbers across follow-ups. When the user chooses items, carry their scope forward. Flag shared files or dependencies before splitting implementation. Leave execution for a request to act.

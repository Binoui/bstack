---
name: board
description: Explore visually distinct product or interaction directions before implementation. Use for bstack board, /board, or a request to compare visual alternatives in a mockup.
---

# Board

Read [working together](../bstack/references/working.md). Work in a disposable prototype. Keep product files unchanged until a direction is chosen and implementation requested.

1. Find the decision the owner is trying to make. Check existing visuals and constraints. Use the same representative content, viewport and state across alternatives.
2. Show two or three meaningfully different options unless the user specifies another count. Label them A, B and C. Change layout or interaction where it matters. Make controls work if interaction is the decision. Include the hard state, such as a crowded tree, narrow phone or empty library.
3. In T3, create self-contained HTML and use `html_preview` at 390 px and at the intended width. Inspect, fix overflow and errors, then call `html_render` in the user's thread. A child returns the board path to its parent. Outside T3 use an available local preview and give the user the artifact. Label mock data.
4. Recommend a direction and the tradeoff that matters. Keep labels stable for replies like "B with A's active indicator." Preserve the chosen pieces as a short acceptance checklist. A preference on its own does not authorize implementation.

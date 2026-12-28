---
name: show
description: Demonstrate a working change with real evidence, especially before-and-after captures, short clips or a live repro. Use for bstack show, /show or requests to see an actual result.
---

# Show

Read [working together](../bstack/references/working.md). Demonstrate the selected version. Leave product code, installed apps and PR state alone.

- Identify the behavior in question and its best observable proof. Use a project's verifier and safe test fixtures. For Canopy use the private desktop verifier or the debug-only Android verifier. If proof would replace an installed app, use an isolated test device or report the gap. For SlopArena follow the project's game and editor controls. Never borrow a live profile for the demonstration.
- For motion, use a short clip at the normal viewing angle. For layout, show the relevant screen and state. For a nonvisual change, use a minimal reproduction, trace or measured outcome. Compare identical inputs and conditions if a baseline is available. Label versions and note differences.
- Inspect what you captured and verify that it shows the claimed behavior. If the real app is unavailable, state the gap. A mockup or a passing unit test cannot stand in for observed behavior.
- Put the proof where the user can see it. Use T3's visual rules for a comparison, and attach original media for a requested clip or still. Give the shortest way to reproduce the result. Clean up only the test resources you created.

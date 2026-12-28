---
name: dogfood
description: Update the user's installed app for testing. Use for dogfood, /dogfood, bstack dogfood, an explicit merge and rebuild request or a request to install a particular app build locally. An install-only request skips merging.
---

# Dogfood

Read [delivery checks](../bstack/references/delivery.md). A question or a reference to dogfooding gives no authority to act. Confirm the application, device or machine, checkout, installation procedure and rollback path before starting. Check that the target can be reached and is authorized. If the installation step is unavailable, explain the blocker before any merge. Only continue with an independently requested action.

1. For a combined request, complete [ship](../ship/SKILL.md) on the specific change. If it already landed, verify the merge. If the user only requested a local update, skip publication and merging.
2. Confirm the target checkout contains the intended revision. Preserve local changes. Use a clean, current main checkout where required and fast-forward only when safe. Do not install an unverified branch or silently include unrelated changes.
3. Use the project's supported local update process. Keep the previous build recoverable. For Canopy desktop use the main checkout's `scripts/rebuild-desktop` on the designated desktop machine. Respect Alfred's build limits and keep interactive verification on Robofix. Never launch the live profile for a check. On a physical Android device only use the debug package.
4. Verify the installed build separately from the merge and compile. Use the project's private smoke checks where available. If installation fails, report what landed, what remains installed and how to recover. Never claim an update on a machine that was not checked.

Stop at the user's local installation. No public release, service deployment or distribution to other devices.

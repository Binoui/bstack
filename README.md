# bstack

**My personal, experimental setup for working in [T3 Code](https://github.com/pingdotgg/t3code).** I built it because I kept opening new threads, repeating project context and trying to remember which skill to call. I wanted to stay in one conversation and describe what I wanted done.

I use [pstack](https://github.com/cursor/plugins/tree/main/pstack) for the engineering playbooks. bstack adds the parts specific to how I work, like comparing mockups, handing work to another machine and deciding who merges a PR. These are instructions for an agent. The host provides the tools, models and permissions.

## Start with a goal

> /bstack Figure out why startup got slower.

Then just say “fix it, keep it local” or “get it ready for me to merge.” The first stops after testing. The second leaves a reviewed PR open. I use `/ship` when I want the agent to merge it.

Type **`/bstack help`** for the interactive guide. Pick a shortcut to see an example and what it will do. In [T3's skill picker](https://t3.codes/docs/composer), `$bstack help` works even if skills are hidden from the slash menu.

![bstack shortcut guide. Explore with worth, borrow and board. Check progress with project-ketchup, build with go and see the result with show. Use ready for an open PR, ship to merge, or dogfood to merge and install.](docs/commands.png)

You can also save [the HTML guide](skills/bstack/assets/commands.html) and open it offline, or browse the [skill instructions](skills/). Selecting or copying an example never runs it.

## Install

I use Linux, Git and Python 3.10+. Install on the machine that runs the agent. Review the [installer](bstack) and skills before enabling them, especially the ones that can push, merge or install software.

1. For the full workflow, use Node.js and [Vercel's skills CLI](https://github.com/vercel-labs/skills) to run `npx skills add backnotprop/pstack -g`. Select the full skill set from [the standalone mirror](https://github.com/backnotprop/pstack). Skip this if you already have pstack in `~/.agents/skills`. Without pstack, bstack uses simpler built-in checks.
2. Clone bstack somewhere you'll keep it. The installer creates ten symlinks in `~/.agents/skills` and refuses to replace existing paths.

   ```sh
   git clone https://github.com/Binoui/bstack.git
   cd bstack
   ./bstack install
   ./bstack doctor
   ```

3. If Claude Code uses a separate directory, also run `./bstack install --skills-dir "$HOME/.claude/skills"`. Start a fresh agent session and try `/bstack help`.

**Update** with `git pull --ff-only` in the checkout. Changes there affect the linked skills. **Uninstall** with `./bstack uninstall` before moving or deleting the checkout. Repeat with the same `--skills-dir` for any extra installation.

## What's personal here

The [coordinator template](templates/coordinator.md) is optional. My machine names, project examples and [model preferences](config/) are specific to my setup. Keep your own machine routing, test commands and installation rules in your project's instructions. The installer leaves your settings and project files alone.

`./bstack doctor` checks the links and reports available pstack guides. `./bstack doctor --pstack` also compares your setup against my saved versions and model choices. Differences are expected. Run `python3 -m unittest discover -s tests -v` to test the installer in disposable home directories.

## Credits

- [Theo Browne](https://github.com/t3dotgg) and the [T3 Code team](https://github.com/pingdotgg/t3code) built the environment I use for threads, worktrees, remote agents and inline previews. Theo's [tstack](https://github.com/t3dotgg/tstack) inspired the separate “ready for me” and “merge it” shortcuts.
- [Lauren Tan (@poteto)](https://github.com/poteto) created [pstack](https://github.com/cursor/plugins/blob/main/pstack/README.md). Its `poteto-mode` inspired the single entry point. bstack [reads the installed playbooks and principles](skills/bstack/references/engineering.md) for design, debugging, performance work and review. Thanks to [backnotprop](https://github.com/backnotprop/pstack) for the standalone mirror.
- The skills follow the [Agent Skills format](https://agentskills.io/home). I used [OpenAI Codex](https://github.com/openai/codex) and its [skill creator](https://github.com/openai/skills/tree/main/skills/.system/skill-creator) to develop and test this setup.

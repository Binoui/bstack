"""Integration checks with disposable homes. No provider, Git host or app is contacted."""
import json
import os
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
COMMANDS = {"worth", "borrow", "board", "go", "show", "project-ketchup", "ready", "ship", "dogfood"}


class CommandGuide(HTMLParser):
    def __init__(self):
        super().__init__()
        self.entries = []

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == "button" and "data-id" in fields:
            self.entries.append(fields)


class BstackTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.target = self.home / ".agents/skills"

    def cli(self, *args, ok=True):
        result = subprocess.run(
            [ROOT / "bstack", *args], cwd=self.home, env=dict(os.environ, HOME=str(self.home)),
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0 if ok else 1, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result

    def test_installed_routes_reach_their_instructions(self):
        self.cli("install")
        self.assertEqual({p.name for p in self.target.iterdir()}, COMMANDS | {"bstack"})
        entry = SKILLS / "bstack/SKILL.md"
        links = {}
        for f in SKILLS.rglob("*.md"):
            installed = self.target / f.relative_to(SKILLS)
            self.assertTrue(installed.samefile(f))
            text = installed.read_text()
            if f.name == "SKILL.md":
                self.assertIn(f"name: {f.parent.name}\n", text.split("---")[1])
            links[f] = set()
            for relative in re.findall(r"\]\(([^)]+\.md)\)", text):
                linked = (installed.parent / relative).resolve(strict=True)
                self.assertTrue(linked.is_relative_to(SKILLS), linked)
                links[f].add(linked)
        self.assertEqual({p.parent.name for p in links[entry] if p.name == "SKILL.md"}, COMMANDS)
        visited = set()
        todo = {entry}
        while todo:
            page = todo.pop()
            visited.add(page)
            todo.update(links[page] - visited)
        self.assertEqual(visited, set(links))

    def test_installed_help_has_one_example_per_skill(self):
        self.cli("install")
        root = self.target / "bstack"
        asset = "assets/commands.html"
        self.assertIn(f"]({asset})", (root / "SKILL.md").read_text())
        guide = CommandGuide()
        guide.feed((root / asset).read_text())
        self.assertCountEqual([row["data-id"] for row in guide.entries],
                              [path.name for path in self.target.iterdir()])
        for row in guide.entries:
            self.assertTrue(row["data-example"].strip())
            self.assertTrue(row["data-hint"].strip())

    def test_repeat_install_then_uninstall_leaves_other_work_untouched(self):
        self.target.mkdir(parents=True)
        existing = self.target / "ketchup"
        existing.mkdir()
        (existing / "SKILL.md").write_text("chat only")
        self.cli("install")
        self.cli("install")
        replaced = self.target / "go"
        replaced.unlink()
        replaced.symlink_to(existing)
        self.cli("uninstall")
        self.cli("uninstall")
        self.assertEqual(set(self.target.iterdir()), {existing, replaced})
        self.assertEqual((replaced / "SKILL.md").read_text(), "chat only")

    def test_collision_prevents_partial_install(self):
        self.target.mkdir(parents=True)
        conflict = self.target / "dogfood"
        conflict.mkdir()
        self.cli("install", ok=False)
        self.assertEqual(list(self.target.iterdir()), [conflict])
        conflict.rmdir()
        conflict.symlink_to("missing")
        self.cli("install", ok=False)
        self.assertEqual(list(self.target.iterdir()), [conflict])
        self.assertEqual(conflict.readlink(), Path("missing"))

    def test_custom_path_with_spaces_and_read_only_diagnostics(self):
        dest = self.home / "other skills"
        self.cli("install", "--skills-dir", dest)
        self.cli("doctor", "--skills-dir", dest)
        result = self.cli("doctor", "--skills-dir", dest, "--pstack", ok=False)
        self.assertIn("Missing optional integration", result.stderr)
        self.assertFalse(self.target.exists())
        self.assertEqual(len(list(dest.iterdir())), 10)
        self.cli("uninstall", "--skills-dir", dest)
        self.assertEqual(list(dest.iterdir()), [])

    def test_standalone_doctor_checks_links_without_pstack(self):
        self.cli("install")
        self.assertIn("standalone", self.cli("doctor").stdout)
        link = self.target / "bstack"
        link.unlink()
        link.symlink_to(self.target / "board")
        result = self.cli("doctor", ok=False)
        self.assertIn(str(link), result.stderr)
        self.assertTrue(link.samefile(self.target / "board"))

    def test_doctor_checks_the_live_guides_even_for_an_alternate_install(self):
        dest = self.home / ".claude/skills"
        self.cli("install", "--skills-dir", dest)
        guide = (dest / "bstack/references/engineering.md").read_text()
        resources = {Path(p) for p in re.findall(r"`([a-z-]+/SKILL\.md)`", guide)}
        resources.update(Path("poteto-mode/playbooks") / name
                         for name in re.findall(r"`([a-z-]+\.md)`", guide))
        bug = Path("poteto-mode/playbooks/bug-fix.md")
        self.assertIn(bug, resources)
        self.assertIn(Path("architect/SKILL.md"), resources)
        alternative = Path("figure-it-out/SKILL.md")
        resources.remove(alternative)
        for path in resources:
            file = self.target / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text("a local guide")
        result = self.cli("doctor", "--skills-dir", dest)
        self.assertIn(f"{len(resources)} pstack guides", result.stdout)
        (self.target / "poteto-mode/playbooks/orchestrate.md").unlink()
        self.assertIn("orchestrate.md", self.cli("doctor", "--skills-dir", dest).stdout)
        (self.target / alternative).parent.mkdir()
        (self.target / alternative).write_text("current pstack")
        result = self.cli("doctor", "--skills-dir", dest)
        self.assertIn(f"{len(resources)} pstack guides", result.stdout)
        (self.target / bug).unlink()
        (self.target / "architect/SKILL.md").write_text("")
        result = self.cli("doctor", "--skills-dir", dest)
        self.assertIn(str(bug), result.stdout)
        self.assertIn("architect/SKILL.md", result.stdout)
        strict = self.cli("doctor", "--skills-dir", dest, "--pstack", ok=False)
        self.assertIn(str(bug), strict.stderr)
        self.assertFalse((self.target / bug).exists())
        self.assertEqual((self.target / "architect/SKILL.md").read_text(), "")

    def test_unreadable_pstack_config_is_only_consulted_on_request(self):
        self.cli("install")
        path = self.target.parent / "pstack-models.json"
        path.write_text("invalid json")
        self.cli("doctor")
        self.cli("doctor", "--pstack", ok=False)
        self.assertEqual(path.read_text(), "invalid json")

    def test_roles_include_all_targets_in_order(self):
        config = json.loads((ROOT / "config/pstack-models.json").read_text())
        roles = config["roles"]
        lines = dict(line.split(": ", 1) for line in self.cli("models").stdout.splitlines())
        self.assertEqual(set(roles), set(lines))
        for role, targets in roles.items():
            keys = targets if isinstance(targets, list) else [targets]
            expected = [config["targets"][name]["model"] for name in keys]
            self.assertEqual([v.split(" ")[0] for v in lines[role].split(", ")], expected)
        self.assertFalse(self.target.exists())

    def test_doctor_flags_role_drift_without_rewriting(self):
        self.cli("install")
        for filename in ("pstack-models.json", "pstack-t3.md"):
            (self.target.parent / filename).write_bytes((ROOT / "config" / filename).read_bytes())
        sheet = self.target.parent / "pstack-models.md"
        sheet.write_text(self.cli("models").stdout + "qa checks: different-model (high)\n")
        before = sheet.read_bytes()
        self.cli("doctor")
        result = self.cli("doctor", "--pstack", ok=False)
        self.assertIn("Check readable model sheet for qa checks", result.stderr)
        self.assertEqual(sheet.read_bytes(), before)

    def test_fingerprints_detect_changed_reference_and_ignore_bytecode(self):
        lock = json.loads((ROOT / "config/pstack.lock.json").read_text())
        for name in lock:
            folder = self.target / name
            folder.mkdir(parents=True)
            (folder / "SKILL.md").write_text(name)
        original = json.loads(self.cli("fingerprints").stdout)
        (folder / "noise.pyc").write_text("runtime cache")
        self.assertEqual(original, json.loads(self.cli("fingerprints").stdout))
        (folder / "reference.md").write_text("changed")
        updated = json.loads(self.cli("fingerprints").stdout)
        self.assertEqual([k for k in original if updated[k] != original[k]], [name])


if __name__ == "__main__":
    unittest.main()

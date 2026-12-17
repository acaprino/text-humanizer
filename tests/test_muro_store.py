import json
import os
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUG = "text-humanizer"
HOSTS = (
    "claude-code",
    "codex",
    "antigravity",
    "opencode",
    "pi",
    "hermes",
    "vscode-copilot",
)
REFERENCE_FILES = (
    "rules.md",
    "italiano.md",
    "pattern-catalog.md",
    "upstream-license.txt",
)


class MuroProjectStoreTests(unittest.TestCase):
    def test_mp_archive_and_store_layout(self):
        mp_file = ROOT / f"{SLUG}.mp"
        self.assertTrue(mp_file.is_file(), f"{SLUG}.mp must exist at repository root")

        with zipfile.ZipFile(mp_file) as archive:
            names = archive.namelist()
            self.assertEqual(names[0], "mimetype")
            info0 = archive.infolist()[0]
            self.assertEqual(info0.compress_type, zipfile.ZIP_STORED)
            self.assertEqual(
                archive.read("mimetype").decode("ascii"),
                "application/vnd.muro.project+zip",
            )

            for required in (
                "project.json",
                "sources.json",
                "delivery.json",
                "entries.json",
                "ROUTER.md",
                "guide-examples.json",
                "eval-cases.json",
                "records.json",
                "history.json",
                "CHANGELOG.md",
                "capabilities/text-humanize.md",
                "inputs/text-humanizer/LICENSE",
                "inputs/text-humanizer/skills/humanize/SKILL.md",
                "inputs/text-humanizer/skills/humanize/references/rules.md",
                "inputs/text-humanizer/skills/humanize/references/italiano.md",
                "inputs/text-humanizer/skills/humanize/references/pattern-catalog.md",
                "inputs/text-humanizer/skills/humanize/references/upstream-license.txt",
                "inputs/text-humanizer/agents/text-humanizer.md",
                f"release/{SLUG}/GUIDE.html",
                f"release/{SLUG}/NOTICE.md",
                f"release/{SLUG}/LICENSES/text-humanizer.txt",
            ):
                self.assertIn(required, names, required)

            for host in HOSTS:
                self.assertIn(f"release/{SLUG}/adapters/{host}/INSTALL.md", names, host)

            meta = json.loads(archive.read("project.json").decode("utf-8"))
            sources = json.loads(archive.read("sources.json").decode("utf-8"))
            delivery = json.loads(archive.read("delivery.json").decode("utf-8"))
            entries = json.loads(archive.read("entries.json").decode("utf-8"))

        self.assertEqual(meta["slug"], SLUG)
        self.assertEqual(meta["name"], "Text Humanizer")
        self.assertEqual(
            meta["repository"],
            {
                "url": "https://github.com/acaprino/text-humanizer",
                "branch": "main",
                "tag_prefix": "text-humanizer-v",
            },
        )
        self.assertRegex(meta["version"], r"^[0-9]+\.[0-9]+\.[0-9]+$")
        self.assertEqual(sources["plugin"]["slug"], SLUG)
        self.assertEqual(sources["plugin"]["version"], meta["version"])
        self.assertEqual(sources["sources"][0]["pin"], "static")
        self.assertEqual(
            sources["sources"][0]["commit"],
            "c4d8276cd0c7dea91a60c9ba49431785d07aea1c",
        )
        self.assertIn(
            "skills/humanize/references/upstream-license.txt",
            sources["sources"][0]["notice_paths"],
        )
        self.assertFalse(delivery.get("always_on"))
        self.assertFalse(delivery.get("hooks"))
        self.assertEqual(
            [e["name"] for e in entries["entries"]],
            ["text-humanizer-humanize"],
        )

    def test_ready_for_claude_codex_and_gemini(self):
        # Legacy standalone Claude plugin files stay removed so Claude Code uses the Muro adapter
        for legacy in ("agents", "evals", ".claude-plugin/plugin.json", "skills/humanize"):
            self.assertFalse((ROOT / legacy).exists(), f"Legacy path still present: {legacy}")

        # Claude Code marketplace
        claude_mp = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(claude_mp["name"], SLUG)
        self.assertEqual(
            claude_mp["plugins"][0]["source"],
            f"./{SLUG}/adapters/claude-code",
        )

        # Codex marketplace
        codex_mp = json.loads((ROOT / ".agents" / "plugins" / "marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(codex_mp["name"], SLUG)
        self.assertEqual(
            codex_mp["plugins"][0]["source"]["path"],
            f"./{SLUG}/adapters/codex",
        )

        # Gemini CLI extension, skill, command and byte-for-byte reference sync with text-humanizer.mp
        gemini_ext = json.loads((ROOT / "gemini-extension.json").read_text(encoding="utf-8"))
        self.assertEqual(gemini_ext["name"], SLUG)
        self.assertEqual(gemini_ext["version"], "0.0.1")
        self.assertTrue((ROOT / "skills" / SLUG / "SKILL.md").is_file())
        self.assertTrue((ROOT / "commands" / SLUG / "humanize.toml").is_file())

        with zipfile.ZipFile(ROOT / f"{SLUG}.mp") as archive:
            for ref in REFERENCE_FILES:
                expected = archive.read(f"inputs/{SLUG}/skills/humanize/references/{ref}")
                actual = (ROOT / "skills" / SLUG / "references" / ref).read_bytes()
                self.assertEqual(actual, expected, f"Gemini reference out of sync with .mp: {ref}")

        # Built Muro adapters staged at root text-humanizer/
        for host in HOSTS:
            self.assertTrue((ROOT / SLUG / "adapters" / host / "INSTALL.md").is_file(), host)

        notice = (ROOT / SLUG / "NOTICE.md").read_text(encoding="utf-8")
        self.assertIn("upstream-license.txt", notice)

        workflow = (ROOT / ".github" / "workflows" / "release.yml").read_text(encoding="utf-8")
        self.assertIn("acaprino/mukade/.github/workflows/project-store.yml@", workflow)

    def test_unpacked_muro_project_gate(self):
        project_env = os.environ.get("MURO_PROJECT")
        if not project_env:
            self.skipTest("MURO_PROJECT not set")
        unpacked = Path(project_env)
        meta = json.loads((unpacked / "project.json").read_text(encoding="utf-8"))
        sources = json.loads((unpacked / "sources.json").read_text(encoding="utf-8"))
        self.assertEqual(meta["slug"], SLUG)
        self.assertEqual(sources["plugin"]["slug"], SLUG)
        self.assertTrue((unpacked / "capabilities" / "text-humanize.md").is_file())
        self.assertTrue((unpacked / "release" / SLUG / "GUIDE.html").is_file())


if __name__ == "__main__":
    unittest.main()

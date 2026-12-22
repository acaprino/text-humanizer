import json
import os
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUG = "text-humanizer"
SKILL = "skills/text-humanizer/SKILL.md"
CAPABILITY = "capabilities/text-humanize.md"
HOSTS = ("claude-code", "codex", "pi", "opencode", "hermes", "antigravity", "deepseek", "vscode-copilot")


def split_front_matter(text):
    """The front matter and the body of a Markdown file that starts with one."""
    _, front, body = text.split("---\n", 2)
    return front, body.strip()


class StoreTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with zipfile.ZipFile(ROOT / f"{SLUG}.mp") as archive:
            cls.first = archive.infolist()[0]
            cls.files = {name: archive.read(name) for name in archive.namelist()}

    def text(self, name):
        return self.files[name].decode("utf-8")

    def document(self, name):
        return json.loads(self.files[name])

    def test_the_project_file_is_a_mukade_project_with_a_build_for_every_host(self):
        self.assertEqual((self.first.filename, self.first.compress_type), ("mimetype", zipfile.ZIP_STORED))
        self.assertEqual(self.text("mimetype"), "application/vnd.mukade.project+zip")
        for host in HOSTS:
            self.assertIn(f"release/{SLUG}/adapters/{host}/INSTALL.md", self.files)

    def test_the_versions_and_the_repository_agree(self):
        project, plugin = self.document("project.json"), self.document("sources.json")["plugin"]
        self.assertEqual((project["slug"], plugin["slug"]), (SLUG, SLUG))
        self.assertRegex(project["version"], r"^\d+\.\d+\.\d+$")
        self.assertEqual(plugin["version"], project["version"])
        self.assertEqual(project["repository"], {
            "url": "https://github.com/acaprino/text-humanizer",
            "branch": "main",
            "tag_prefix": "text-humanizer-v",
        })

    def test_the_method_is_one_text_everywhere(self):
        front, method = split_front_matter((ROOT / SKILL).read_text(encoding="utf-8"))
        self.assertEqual(split_front_matter(self.text(f"inputs/{SLUG}/{SKILL}"))[1], method)
        packaged = [name for name in self.files if name.endswith(CAPABILITY)]
        self.assertGreater(len(packaged), len(HOSTS))
        for name in packaged:
            body = split_front_matter(self.text(name))[1]
            self.assertEqual(body.split("\n## Sources\n")[0].strip(), method, name)
        self.assertIn(self.document("sources.json")["plugin"]["description"], front)

    def test_an_agent_opens_the_method_directly(self):
        installed = f"release/{SLUG}/adapters/claude-code/skills/"
        skill = self.text(f"{installed}{SLUG}/SKILL.md")
        self.assertIn(f"]({CAPABILITY})", skill)
        self.assertEqual([name for name in self.files if name.startswith(installed) and name.endswith("/SKILL.md")],
                         [f"{installed}{SLUG}/SKILL.md"])

    def test_nothing_of_another_project_is_carried(self):
        source, = self.document("sources.json")["sources"]
        self.assertEqual((source["id"], source["repo_url"]), (SLUG, "https://github.com/acaprino/text-humanizer"))
        self.assertRegex(source["commit"], r"^[0-9a-f]{40}$")
        self.assertEqual(source["selected_paths"], [SKILL])
        self.assertFalse(source["notice_paths"])
        licences = {Path(name).name for name in self.files if "/LICENSES/" in name}
        self.assertEqual(licences, {f"{SLUG}.txt"})
        self.assertFalse([name for name in self.files if "custom-instructions" in name])

    def test_no_text_is_always_on(self):
        delivery = self.document("delivery.json")
        self.assertFalse(delivery.get("always_on") or delivery.get("hooks"))

    def test_the_hosts_find_the_plugin(self):
        claude = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(claude["plugins"][0]["source"], f"./{SLUG}/adapters/claude-code")
        codex = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(codex["plugins"][0]["source"]["path"], f"./{SLUG}/adapters/codex")
        gemini = json.loads((ROOT / "gemini-extension.json").read_text(encoding="utf-8"))
        self.assertEqual(gemini["name"], SLUG)
        self.assertTrue((ROOT / f"commands/{SLUG}/humanize.toml").is_file())

    def test_the_release_uses_one_revision_of_mukade(self):
        workflow = (ROOT / ".github/workflows/release.yml").read_text(encoding="utf-8")
        revision, = {line.split("@")[1].strip() for line in workflow.splitlines() if "project-store.yml@" in line}
        self.assertRegex(revision, r"^[0-9a-f]{40}$")
        self.assertIn(f"mukade_ref: {revision}\n", workflow)

    def test_the_unpacked_project_holds_the_release(self):
        unpacked = os.environ.get("MUKADE_PROJECT")
        if not unpacked:
            self.skipTest("MUKADE_PROJECT is not set")
        self.assertEqual((Path(unpacked) / CAPABILITY).read_bytes(), self.files[CAPABILITY])
        self.assertTrue((Path(unpacked) / f"release/{SLUG}/GUIDE.html").is_file())


if __name__ == "__main__":
    unittest.main()

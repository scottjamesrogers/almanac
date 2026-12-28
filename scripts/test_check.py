# /// script
# requires-python = ">=3.11"
# dependencies = ["PyYAML==6.0.5"]
# ///
"""Tests for check.py, run against temporary repositories.

Run from the repository root: uv run scripts/test_check.py
"""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CHECK = Path(__file__).with_name("check.py")
PACKAGES = "scottjamesrogers/almanac/packages"


def instruction(chars, description="An instruction", extra=""):
    """An instruction source of exactly `chars` characters."""
    head = f"---\ndescription: {description}\n{extra}---\n\n## Rule\n\n"
    body = "x" * (chars - len(head) - 1) + "\n"
    text = head + body
    assert len(text) == chars, len(text)
    return text


def profile(*refs):
    lines = "".join(f"    - {ref}\n" for ref in refs)
    return f"name: p\nversion: 0.0.0\ndependencies:\n  apm:\n{lines}"


def skill(name, description="Does a thing."):
    return f"---\nname: {name}\ndescription: {description}\n---\n\n# {name}\n"


class Repo:
    """A temporary git repository holding the files given."""

    def __init__(self, files):
        self._dir = tempfile.TemporaryDirectory()
        self.root = Path(self._dir.name)
        self.write(files)
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        subprocess.run(["git", "-C", str(self.root), "add", "-A"], check=True)

    def write(self, files):
        for path, content in files.items():
            target = self.root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(content, bytes):
                target.write_bytes(content)
            else:
                target.write_bytes(content.encode("utf-8"))

    def check(self, env=None):
        result = subprocess.run(
            [sys.executable, str(CHECK), "--root", str(self.root)],
            capture_output=True,
            text=True,
            env={**os.environ, **(env or {})},
        )
        return result.returncode, result.stdout + result.stderr

    def close(self):
        self._dir.cleanup()


def base(**overrides):
    """A valid repository: one profile, one package with one instruction."""
    files = {
        "profiles/p/apm.yml": profile(f"{PACKAGES}/core#2.0.x"),
        "packages/core/apm.yml": "name: core\nversion: 0.0.0\n",
        "packages/core/.apm/instructions/a.instructions.md": instruction(400),
    }
    files.update(overrides)
    return files


class CheckTestCase(unittest.TestCase):
    def repo(self, files):
        repo = Repo(files)
        self.addCleanup(repo.close)
        return repo

    def assertPasses(self, files):
        code, out = self.repo(files).check()
        self.assertEqual(code, 0, out)
        return out

    def assertFails(self, files, *expected):
        code, out = self.repo(files).check()
        self.assertNotEqual(code, 0, out)
        for text in expected:
            self.assertIn(text, out)
        return out


class AlwaysOnBudget(CheckTestCase):
    def test_a_profile_at_exactly_the_budget_passes(self):
        out = self.assertPasses(
            base(**{"packages/core/.apm/instructions/a.instructions.md": instruction(2000)})
        )
        self.assertIn("p: 500 estimated tokens of 500, 0 to spare", out)

    def test_one_character_over_the_budget_fails(self):
        out = self.assertFails(
            base(**{"packages/core/.apm/instructions/a.instructions.md": instruction(2001)}),
            "p: 501 estimated tokens of 500, over by 1",
        )
        self.assertNotIn("to spare", out)

    def test_frontmatter_counts_towards_the_budget(self):
        self.assertFails(
            base(**{
                "packages/core/.apm/instructions/a.instructions.md":
                    instruction(2001, extra="owner: me\n"),
            }),
            "p: 501 estimated tokens",
        )

    def test_a_second_package_counts_towards_the_budget(self):
        self.assertFails(
            base(**{
                "profiles/p/apm.yml": profile(f"{PACKAGES}/core#2.0.x", f"{PACKAGES}/extra#1.0.x"),
                "packages/core/.apm/instructions/a.instructions.md": instruction(1000),
                "packages/extra/.apm/instructions/b.instructions.md": instruction(1001),
            }),
            "p: 501 estimated tokens",
        )

    def test_each_profile_is_counted_on_its_own(self):
        out = self.assertPasses(
            base(**{
                "profiles/q/apm.yml": profile(f"{PACKAGES}/extra"),
                "packages/extra/.apm/instructions/b.instructions.md": instruction(1999),
            })
        )
        self.assertIn("p: 100 estimated tokens of 500, 400 to spare", out)
        self.assertIn("q: 500 estimated tokens of 500, 0 to spare", out)


class PackageReferences(CheckTestCase):
    def test_a_reference_without_a_ref_resolves(self):
        out = self.assertPasses(base(**{"profiles/p/apm.yml": profile(f"{PACKAGES}/core")}))
        self.assertIn("p: 100 estimated tokens", out)

    def test_an_object_form_reference_resolves(self):
        out = self.assertPasses(base(**{
            "profiles/p/apm.yml": profile(
                "git: scottjamesrogers/almanac\n      path: packages/core\n      ref: core-v2.0.0"
            ),
        }))
        self.assertIn("p: 100 estimated tokens", out)

    def test_a_skills_subset_leaves_the_count_unchanged(self):
        out = self.assertPasses(base(**{
            "profiles/p/apm.yml": profile(
                "git: scottjamesrogers/almanac\n      path: packages/core\n"
                "      skills: [grilling]"
            ),
        }))
        self.assertIn("p: 100 estimated tokens", out)

    def test_a_third_party_reference_fails(self):
        self.assertFails(
            base(**{"profiles/p/apm.yml": profile(f"{PACKAGES}/core", "someone/tools#1.0.x")}),
            "profiles/p/apm.yml", "unresolved package reference", "someone/tools#1.0.x",
        )

    def test_an_object_form_reference_elsewhere_fails(self):
        self.assertFails(
            base(**{
                "profiles/p/apm.yml": profile("git: someone/tools\n      path: packages/core"),
            }),
            "profiles/p/apm.yml", "unresolved package reference",
        )

    def test_a_missing_package_folder_fails(self):
        self.assertFails(
            base(**{"profiles/p/apm.yml": profile(f"{PACKAGES}/core", f"{PACKAGES}/gone#1.0.x")}),
            "profiles/p/apm.yml", "unresolved package reference", f"{PACKAGES}/gone#1.0.x",
        )

    def test_a_package_folder_with_no_files_the_checks_consider_fails(self):
        repo = self.repo(base(**{
            "profiles/p/apm.yml": profile(f"{PACKAGES}/core", f"{PACKAGES}/ghost"),
            ".gitignore": "packages/stale/\n",
            "packages/stale/apm.yml": "name: stale\n",
        }))
        (repo.root / "packages" / "ghost").mkdir()
        code, out = repo.check()
        self.assertNotEqual(code, 0, out)
        self.assertIn(f"unresolved package reference {PACKAGES}/ghost", out)
        repo.write({"profiles/p/apm.yml": profile(f"{PACKAGES}/core", f"{PACKAGES}/stale")})
        code, out = repo.check()
        self.assertNotEqual(code, 0, out)
        self.assertIn(f"unresolved package reference {PACKAGES}/stale", out)

    def test_a_package_listed_twice_is_counted_once(self):
        out = self.assertPasses(base(**{"profiles/p/apm.yml": profile(
            f"{PACKAGES}/core", f"{PACKAGES}/core#2.0.x")}))
        self.assertIn("p: 100 estimated tokens", out)

    def test_an_ignored_instruction_is_not_counted(self):
        out = self.assertPasses(base(**{
            ".gitignore": "packages/core/.apm/instructions/local.instructions.md\n",
            "packages/core/.apm/instructions/local.instructions.md": instruction(4000),
        }))
        self.assertIn("p: 100 estimated tokens", out)

    def test_dependencies_that_are_not_a_list_fail_once(self):
        out = self.assertFails(
            base(**{"profiles/p/apm.yml": "name: p\ndependencies:\n  apm: scottjamesrogers\n"}),
            "1 problem(s) found", "profiles/p/apm.yml", "dependencies.apm isn't a list",
        )
        self.assertNotIn("unresolved", out)

    def test_a_profile_that_is_not_a_mapping_fails(self):
        self.assertFails(
            base(**{"profiles/p/apm.yml": f"- {PACKAGES}/core\n"}),
            "p: not counted", "profiles/p/apm.yml: isn't a YAML mapping",
        )

    def test_an_empty_profile_fails(self):
        self.assertFails(
            base(**{"profiles/p/apm.yml": ""}),
            "p: not counted", "profiles/p/apm.yml: isn't a YAML mapping",
        )

    def test_a_package_that_depends_on_a_package_fails(self):
        self.assertFails(
            base(**{
                "packages/core/apm.yml":
                    f"name: core\nversion: 0.0.0\ndependencies:\n  apm:\n    - {PACKAGES}/extra\n",
            }),
            "packages/core/apm.yml", "a package can't depend on another package (ADR 0004)",
        )

    def test_an_instruction_outside_the_instructions_folder_fails(self):
        self.assertFails(
            base(**{"packages/core/.github/instructions/b.instructions.md": instruction(100)}),
            "packages/core/.github/instructions/b.instructions.md",
            "outside <package>/.apm/instructions/",
        )


LOCK = """lockfile_version: '4'
dependencies:
- repo_url: scottjamesrogers/almanac
  deployed_files:
  - .agents/skills/align
  - .claude/skills/align/SKILL.md
"""


class YamlSyntax(CheckTestCase):
    def test_malformed_yaml_fails(self):
        self.assertFails(
            base(**{"packages/core/skills/s/agents/openai.yaml": "interface: [unclosed\n"}),
            "packages/core/skills/s/agents/openai.yaml", "YAML doesn't parse",
        )

    def test_a_later_document_is_checked_too(self):
        self.assertFails(
            base(**{".github/workflows/w.yml": "on: push\n---\nbad: [\n"}),
            ".github/workflows/w.yml", "YAML doesn't parse",
        )

    def test_installed_copies_are_not_checked(self):
        self.assertPasses(base(**{
            "apm.lock.yaml": LOCK,
            ".agents/skills/align/agents/openai.yaml": "interface: [unclosed\n",
            ".claude/skills/align/SKILL.md": "---\nname: wrong\napplyTo: '**'\n---\n",
        }))

    def test_an_ignored_file_is_not_checked(self):
        self.assertPasses(base(**{
            ".gitignore": "apm_modules/\n",
            "apm_modules/x/apm.yml": "name: [unclosed\n",
        }))


SKILL = "packages/core/skills/grilling/SKILL.md"
INSTRUCTION = "packages/core/.apm/instructions/a.instructions.md"


class Frontmatter(CheckTestCase):
    def test_valid_skills_and_instructions_pass(self):
        self.assertPasses(base(**{SKILL: skill("grilling")}))

    def test_additional_metadata_passes(self):
        self.assertPasses(base(**{
            SKILL: "---\nname: grilling\ndescription: Grills.\nargument-hint: \"What?\"\n"
                   "disable-model-invocation: true\nmetadata:\n  credits:\n    author: A\n"
                   "---\n\n# Grilling\n",
        }))

    def test_malformed_frontmatter_fails(self):
        self.assertFails(
            base(**{SKILL: "---\nname: grilling\ndescription: [unclosed\n---\n"}),
            SKILL, "frontmatter doesn't parse",
        )

    def test_missing_frontmatter_fails(self):
        self.assertFails(base(**{SKILL: "# Grilling\n"}), SKILL, "no frontmatter")

    def test_unclosed_frontmatter_fails(self):
        self.assertFails(
            base(**{SKILL: "---\nname: grilling\ndescription: Grills.\n"}),
            SKILL, "frontmatter isn't closed",
        )

    def test_frontmatter_that_is_not_a_mapping_fails(self):
        self.assertFails(
            base(**{SKILL: "---\n- name\n- description\n---\n"}),
            SKILL, "frontmatter isn't a mapping",
        )

    def test_duplicate_keys_fail(self):
        self.assertFails(
            base(**{SKILL: "---\nname: grilling\ndescription: One.\ndescription: Two.\n---\n"}),
            SKILL, "duplicate frontmatter key 'description'",
        )

    def test_duplicate_nested_keys_fail(self):
        self.assertFails(
            base(**{SKILL: "---\nname: grilling\ndescription: One.\n"
                           "metadata:\n  a: 1\n  a: 2\n---\n"}),
            SKILL, "duplicate frontmatter key 'a'",
        )

    def test_a_missing_description_fails(self):
        self.assertFails(
            base(**{INSTRUCTION: "---\nowner: me\n---\n\n## Rule\n"}),
            INSTRUCTION, "no description",
        )

    def test_a_blank_description_fails(self):
        self.assertFails(
            base(**{SKILL: "---\nname: grilling\ndescription: \"  \"\n---\n"}),
            SKILL, "no description",
        )

    def test_a_description_that_is_not_text_fails(self):
        self.assertFails(
            base(**{SKILL: "---\nname: grilling\ndescription: 42\n---\n"}),
            SKILL, "description isn't text",
        )

    def test_a_skill_name_that_differs_from_its_folder_fails(self):
        self.assertFails(
            base(**{SKILL: skill("grill")}),
            SKILL, "name 'grill' doesn't match its folder 'grilling'",
        )

    def test_a_skill_with_no_name_fails(self):
        self.assertFails(
            base(**{SKILL: "---\ndescription: Grills.\n---\n"}),
            SKILL, "name None doesn't match its folder 'grilling'",
        )

    def test_a_disable_model_invocation_that_is_not_a_boolean_fails(self):
        self.assertFails(
            base(**{SKILL: "---\nname: grilling\ndescription: Grills.\n"
                           "disable-model-invocation: \"true\"\n---\n"}),
            SKILL, "disable-model-invocation isn't true or false",
        )

    def test_a_bom_and_crlf_change_neither_the_result_nor_the_count(self):
        text = instruction(2000)
        windows = "\ufeff" + text.replace("\n", "\r\n")
        out = self.assertPasses(base(**{INSTRUCTION: windows, SKILL: "\ufeff" + skill(
            "grilling").replace("\n", "\r\n")}))
        self.assertIn("p: 500 estimated tokens of 500, 0 to spare", out)
        self.assertFails(
            base(**{INSTRUCTION: "\ufeff" + "---\r\nowner: me\r\n---\r\n"}),
            INSTRUCTION, "no description",
        )


class NoApplyTo(CheckTestCase):
    def test_an_empty_apply_to_in_an_instruction_no_profile_installs_fails(self):
        self.assertFails(
            base(**{"packages/unused/.apm/instructions/x.instructions.md":
                    "---\ndescription: Scoped.\napplyTo:\n---\n\n## Rule\n"}),
            "packages/unused/.apm/instructions/x.instructions.md", "applyTo",
        )

    def test_apply_to_outside_packages_fails(self):
        self.assertFails(
            base(**{".github/instructions/x.instructions.md":
                    "---\napplyTo: '**/*.py'\n---\n\nUse type hints.\n"}),
            ".github/instructions/x.instructions.md", "applyTo",
        )

    def test_apply_to_behind_a_bom_fails(self):
        self.assertFails(
            base(**{INSTRUCTION: "\ufeff---\ndescription: Scoped.\napplyTo: '**'\n---\n"}),
            INSTRUCTION, "applyTo",
        )

    def test_an_unreadable_frontmatter_outside_packages_fails(self):
        self.assertFails(
            base(**{"docs/x.instructions.md": "---\napplyTo: [unclosed\n---\n"}),
            "docs/x.instructions.md", "frontmatter doesn't parse",
        )

    def test_other_frontmatter_rules_stop_at_packages(self):
        self.assertPasses(base(**{
            "docs/prose.instructions.md": "---\njust prose\n---\n\nText.\n",
            "docs/twice.instructions.md": "---\nowner: a\nowner: b\n---\n\nText.\n",
            "docs/none.instructions.md": "Text with no frontmatter.\n",
        }))

    def test_apply_to_in_prose_or_an_example_passes(self):
        self.assertPasses(base(**{
            INSTRUCTION: "---\ndescription: About scoping.\n---\n\n"
                         "Don't use applyTo.\n\n```md\n---\napplyTo: '**'\n---\n```\n",
        }))


README = "packages/dev/README.md"


def user_invoked(name):
    return (f"---\nname: {name}\ndescription: Does a thing.\n"
            f"disable-model-invocation: true\n---\n\n# {name}\n")


class PackageReadme(CheckTestCase):
    def test_a_user_invoked_skill_the_readme_does_not_name_fails(self):
        self.assertFails(
            base(**{
                README: "# dev\n\nRun `align`.\n",
                "packages/dev/skills/align/SKILL.md": user_invoked("align"),
                "packages/dev/skills/land/SKILL.md": user_invoked("land"),
            }),
            README, "doesn't name the user-invoked skill `land`",
        )

    def test_a_readme_naming_every_user_invoked_skill_passes(self):
        self.assertPasses(base(**{
            README: "# dev\n\n| Run |\n|---|\n| `align` |\n| `land` |\n",
            "packages/dev/skills/align/SKILL.md": user_invoked("align"),
            "packages/dev/skills/land/SKILL.md": user_invoked("land"),
        }))

    def test_a_model_invoked_skill_needs_no_mention(self):
        self.assertPasses(base(**{
            README: "# dev\n\nRun `align`.\n",
            "packages/dev/skills/align/SKILL.md": user_invoked("align"),
            "packages/dev/skills/tdd/SKILL.md": skill("tdd"),
        }))

    def test_a_package_with_no_readme_is_not_checked(self):
        self.assertPasses(base(**{"packages/dev/skills/land/SKILL.md": user_invoked("land")}))

    def test_a_readme_in_a_package_with_no_skills_passes(self):
        self.assertPasses(base(**{"packages/core/README.md": "# core\n"}))

    def test_a_readme_below_the_package_root_is_not_checked(self):
        self.assertPasses(base(**{
            "packages/dev/docs/README.md": "# Notes\n",
            "packages/dev/skills/land/SKILL.md": user_invoked("land"),
        }))

    def test_a_bare_word_in_prose_does_not_count(self):
        self.assertFails(
            base(**{
                README: "# dev\n\nOnce reviewed, land it.\n",
                "packages/dev/skills/land/SKILL.md": user_invoked("land"),
            }),
            README, "doesn't name the user-invoked skill `land`",
        )

    def test_a_readme_that_is_not_utf8_fails(self):
        self.assertFails(
            base(**{
                README: "# dev\n\nRun `land` \u2014 caf\u00e9.\n".encode("latin-1", "replace"),
                "packages/dev/skills/land/SKILL.md": user_invoked("land"),
            }),
            README, "isn't UTF-8",
        )


class Reporting(CheckTestCase):
    def test_every_problem_is_reported_before_failing(self):
        out = self.assertFails(
            base(**{
                "packages/core/.apm/instructions/a.instructions.md": instruction(2001),
                SKILL: skill("grill"),
                "profiles/p/apm.yml": profile(f"{PACKAGES}/core", "someone/tools"),
                "apm.yml": "name: [unclosed\n",
            }),
            "4 problem(s) found",
            "over by 1", "doesn't match its folder", "unresolved package reference",
            "apm.yml: YAML doesn't parse",
        )
        self.assertNotIn("All checks passed", out)

    def test_a_profile_that_does_not_parse_is_reported_as_not_counted(self):
        self.assertFails(
            base(**{"profiles/p/apm.yml": "name: [unclosed\n"}),
            "p: not counted", "profiles/p/apm.yml: YAML doesn't parse",
        )

    def test_the_budget_is_written_to_the_job_summary(self):
        repo = self.repo(base())
        with tempfile.TemporaryDirectory() as folder:
            summary = Path(folder) / "summary.md"
            summary.write_text("# Earlier step\n")
            code, out = repo.check(env={"GITHUB_STEP_SUMMARY": str(summary)})
            self.assertEqual(code, 0, out)
            text = summary.read_text()
        self.assertTrue(text.startswith("# Earlier step\n"), text)
        self.assertIn("p: 100 estimated tokens of 500, 400 to spare", text)


if __name__ == "__main__":
    unittest.main()

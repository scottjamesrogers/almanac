# /// script
# requires-python = ">=3.11"
# dependencies = ["PyYAML==6.0.5"]
# ///
"""Check this repository's agent context, as CI does on every pull request.

Run from the repository root: uv run scripts/check.py
"""

import argparse
import math
import os
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath

import yaml

# The always-on budget: the most estimated tokens that the always-on
# instructions a profile installs may hold (ADR 0003). Raise it only in a PR
# that says why.
ALWAYS_ON_BUDGET = 500

# The repository whose packages a profile may list. Any other package is an
# unresolved reference, because the budget can't count what isn't checked out.
REPOSITORY = "scottjamesrogers/almanac"


# A frontmatter fence, as APM finds it: a line of three or more hyphens.
FENCE = re.compile(r"^-{3,}\s*$", re.MULTILINE)


class FrontmatterError(Exception):
    pass


class NoFrontmatter(FrontmatterError):
    pass


def read_text(path):
    """A file's text as every machine sees it: UTF-8, no BOM, LF line endings."""
    text = path.read_bytes().decode("utf-8")
    return text.removeprefix("\ufeff").replace("\r\n", "\n")


def estimate_tokens(chars):
    """Estimated tokens: characters divided by four, rounded up once."""
    return math.ceil(chars / 4)


def load_yaml(root, path):
    """A YAML file's first document, or None if it doesn't parse."""
    try:
        return yaml.safe_load(read_text(root / path))
    except (yaml.YAMLError, UnicodeDecodeError):
        return None


def installed_copies(root):
    """The paths apm.lock.yaml records as installed copies."""
    if not (root / "apm.lock.yaml").is_file():
        return []
    lock = load_yaml(root, "apm.lock.yaml")
    if not isinstance(lock, dict):
        return []
    return [
        path.rstrip("/")
        for dependency in lock.get("dependencies") or []
        if isinstance(dependency, dict)
        for path in dependency.get("deployed_files") or []
        if isinstance(path, str)
    ]


def repository_files(root):
    """The files the checks consider: tracked, or untracked and not ignored,
    that still exist, leaving out installed copies."""
    listed = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        capture_output=True, text=True, check=True,
    ).stdout
    installed = installed_copies(root)
    return [
        path
        for path in sorted({path for path in listed.split("\0") if path})
        if (root / path).is_file()
        and not any(path == copy or path.startswith(copy + "/") for copy in installed)
    ]


def resolve(root, ref):
    """The package folder in this checkout that a dependency entry names, or None."""
    if isinstance(ref, str):
        source = ref.split("#", 1)[0]
        if not source.startswith(REPOSITORY + "/"):
            return None
        path = source.removeprefix(REPOSITORY + "/")
    elif isinstance(ref, dict) and ref.get("git") == REPOSITORY:
        path = ref.get("path")
    else:
        return None
    if not isinstance(path, str):
        return None
    parts = PurePosixPath(path).parts
    if len(parts) != 2 or parts[0] != "packages" or parts[1] in (".", ".."):
        return None
    folder = root / path
    return folder if folder.is_dir() else None


def apm_dependencies(data):
    if not isinstance(data, dict) or not isinstance(data.get("dependencies"), dict):
        return []
    return data["dependencies"].get("apm") or []


def package_instructions(package):
    """A package's always-on instruction sources."""
    return sorted((package / ".apm" / "instructions").glob("*.instructions.md"))


class Results:
    """What the checks found: budget lines to report, and findings that fail."""

    def __init__(self):
        self.report = []
        self.findings = []

    def fail(self, where, message):
        self.findings.append(f"{where}: {message}")


def check_budget(root, files, results):
    for manifest in sorted(path for path in files if is_profile(path)):
        name = PurePosixPath(manifest).parent.name
        data = load_yaml(root, manifest)
        if data is None:
            results.report.append(f"{name}: not counted, because {manifest} doesn't parse")
            continue
        chars = 0
        for ref in apm_dependencies(data):
            package = resolve(root, ref)
            if package is None:
                results.fail(manifest, f"unresolved package reference {format_ref(ref)}: "
                                       f"the budget counts only packages in this checkout")
                continue
            for source in package_instructions(package):
                try:
                    chars += len(read_text(source))
                except UnicodeDecodeError:
                    pass  # The frontmatter check reports a source that isn't UTF-8.
        tokens = estimate_tokens(chars)
        line = f"{name}: {tokens} estimated tokens of {ALWAYS_ON_BUDGET}"
        if tokens > ALWAYS_ON_BUDGET:
            line += f", over by {tokens - ALWAYS_ON_BUDGET}"
            results.fail(manifest, f"always-on instructions are over the budget ({line})")
        else:
            line += f", {ALWAYS_ON_BUDGET - tokens} to spare"
        results.report.append(line)


def is_profile(path):
    parts = PurePosixPath(path).parts
    return len(parts) == 3 and parts[0] == "profiles" and parts[2] == "apm.yml"


def format_ref(ref):
    return ref if isinstance(ref, str) else yaml.safe_dump(ref, default_flow_style=True).strip()


def check_packages(root, files, results):
    """Fail on always-on text the budget wouldn't count."""
    for path in files:
        parts = PurePosixPath(path).parts
        if parts[0] != "packages" or len(parts) < 3:
            continue
        if len(parts) == 3 and parts[2] == "apm.yml" and apm_dependencies(load_yaml(root, path)):
            results.fail(path, "a package can't depend on another package (ADR 0004), "
                               "and the budget wouldn't count what it brings in")
        if parts[-1].endswith(".instructions.md") and not (
            len(parts) == 5 and parts[2:4] == (".apm", "instructions")
        ):
            results.fail(path, "instruction source outside <package>/.apm/instructions/, "
                               "where APM may deliver it but the budget doesn't count it")


def problem(error):
    """A one-line description of a YAML or decoding error."""
    return " ".join(str(error).split())


def duplicate_keys(node):
    """Keys that appear twice in one mapping, anywhere in a composed YAML node."""
    found, stack, seen = [], [node], set()
    while stack:
        node = stack.pop()
        if id(node) in seen:
            continue
        seen.add(id(node))
        if isinstance(node, yaml.MappingNode):
            keys = set()
            for key, value in node.value:
                if isinstance(key, yaml.ScalarNode):
                    if key.value in keys:
                        found.append(key.value)
                    keys.add(key.value)
                stack.append(value)
        elif isinstance(node, yaml.SequenceNode):
            stack.extend(node.value)
    return found


def frontmatter(root, path):
    """A Markdown file's frontmatter as a mapping, read the way APM reads it.

    PyYAML keeps the last of two duplicate keys silently, so duplicates are
    found in the composed node graph before the mapping is built."""
    text = read_text(root / path)
    if not FENCE.match(text):
        raise NoFrontmatter("no frontmatter")
    parts = FENCE.split(text, 2)
    if len(parts) < 3:
        raise FrontmatterError("frontmatter isn't closed")
    try:
        node = yaml.compose(parts[1], Loader=yaml.SafeLoader)
        data = yaml.safe_load(parts[1])
    except yaml.YAMLError as error:
        raise FrontmatterError(f"frontmatter doesn't parse: {problem(error)}") from error
    if not isinstance(data, dict):
        raise FrontmatterError("frontmatter isn't a mapping")
    for key in duplicate_keys(node):
        raise FrontmatterError(f"duplicate frontmatter key '{key}'")
    return data


def is_skill(path):
    parts = PurePosixPath(path).parts
    return parts[0] == "packages" and parts[-1] == "SKILL.md"


def is_instruction(path):
    return path.endswith(".instructions.md")


def check_frontmatter(root, files, results):
    """Validate packaged skill and instruction sources, and reject applyTo in
    every instruction source."""
    for path in files:
        packaged = path.startswith("packages/") and (is_skill(path) or is_instruction(path))
        if not (packaged or is_instruction(path)):
            continue
        try:
            data = frontmatter(root, path)
        except NoFrontmatter as error:
            # An instruction with no frontmatter has no applyTo; only a
            # packaged source needs a description.
            if packaged:
                results.fail(path, str(error))
            continue
        except FrontmatterError as error:
            results.fail(path, str(error))
            continue
        except UnicodeDecodeError as error:
            results.fail(path, f"isn't UTF-8: {problem(error)}")
            continue
        if is_instruction(path) and "applyTo" in data:
            results.fail(path, "has an applyTo key: scoped instructions aren't used (ADR 0003)")
        if not packaged:
            continue
        description = data.get("description")
        if not isinstance(description, str) or not description.strip():
            results.fail(path, "no description in its frontmatter")
        if is_skill(path):
            folder = PurePosixPath(path).parent.name
            if data.get("name") != folder:
                results.fail(path, f"name {data.get('name')!r} doesn't match its folder {folder!r}")


def check_yaml(root, files, results):
    for path in files:
        if not path.endswith((".yml", ".yaml")):
            continue
        try:
            for _ in yaml.safe_load_all(read_text(root / path)):
                pass
        except (yaml.YAMLError, UnicodeDecodeError) as error:
            results.fail(path, f"YAML doesn't parse: {problem(error)}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path.cwd(),
                        help="repository root (default: the current directory)")
    args = parser.parse_args(argv)
    results = Results()
    files = repository_files(args.root)
    check_yaml(args.root, files, results)
    check_budget(args.root, files, results)
    check_packages(args.root, files, results)
    check_frontmatter(args.root, files, results)
    heading = "Always-on budget (estimated tokens: characters / 4, rounded up)"
    print(f"{heading}:")
    for line in results.report:
        print(f"  {line}")
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as summary:
            summary.write(f"### {heading}\n\n")
            summary.write("".join(f"- {line}\n" for line in results.report) + "\n")
    if results.findings:
        print(f"\n{len(results.findings)} problem(s) found:")
        for finding in results.findings:
            print(f"  {finding}")
        return 1
    print("\nAll checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

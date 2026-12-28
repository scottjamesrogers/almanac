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

# Where a package keeps its always-on instruction sources: <package>/.apm/instructions/.
INSTRUCTIONS_FOLDER = (".apm", "instructions")

# The frontmatter key that makes a skill user-invoked when it's true.
USER_INVOKED = "disable-model-invocation"

# A frontmatter fence, as APM finds it: a line of three or more hyphens.
FENCE = re.compile(r"^-{3,}\s*$", re.MULTILINE)


class FrontmatterError(Exception):
    pass


class NoFrontmatter(FrontmatterError):
    pass


class Results:
    """What the checks found: budget lines to report, and findings that fail."""

    def __init__(self):
        self.report = []
        self.findings = []

    def fail(self, where, message):
        self.findings.append(f"{where}: {message}")


# Reading files


def read_text(path):
    """A file's text as every machine sees it: UTF-8, no BOM, LF line endings."""
    text = path.read_bytes().decode("utf-8")
    return text.removeprefix("\ufeff").replace("\r\n", "\n")


def one_line(error):
    """An error's message on one line."""
    return " ".join(str(error).split())


# What reading a YAML file can raise; the YAML check reports each such file.
UNREADABLE = (yaml.YAMLError, UnicodeDecodeError)


def load_yaml(root, path):
    """A YAML file's first document."""
    return yaml.safe_load(read_text(root / path))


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
    """A Markdown file's frontmatter, read the way APM reads it, and any keys
    in it that appear twice.

    PyYAML keeps the last of two duplicate keys silently, so duplicates are
    found in the composed node graph, which the data is then built from."""
    text = read_text(root / path)
    if not FENCE.match(text):
        raise NoFrontmatter("no frontmatter")
    parts = FENCE.split(text, 2)
    if len(parts) < 3:
        raise FrontmatterError("frontmatter isn't closed")
    loader = yaml.SafeLoader(parts[1])
    try:
        node = loader.get_single_node()
        data = None if node is None else loader.construct_document(node)
    except yaml.YAMLError as error:
        raise FrontmatterError(f"frontmatter doesn't parse: {one_line(error)}") from error
    finally:
        loader.dispose()
    return data, [] if node is None else duplicate_keys(node)


def apm_dependencies(manifest):
    """A manifest mapping's dependencies.apm entries, or None if they aren't a list."""
    dependencies = manifest.get("dependencies") or {}
    entries = dependencies.get("apm") if isinstance(dependencies, dict) else ()
    entries = [] if entries is None else entries
    return entries if isinstance(entries, list) else None


# Which files are which


def installed_copies(root):
    """The paths apm.lock.yaml records as installed copies."""
    if not (root / "apm.lock.yaml").is_file():
        return []
    try:
        lock = load_yaml(root, "apm.lock.yaml")
    except UNREADABLE:
        return []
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


def segments(path):
    return PurePosixPath(path).parts


def is_profile(path):
    parts = segments(path)
    return len(parts) == 3 and parts[0] == "profiles" and parts[2] == "apm.yml"


def is_instruction(path):
    return path.endswith(".instructions.md")


def instruction_package(path):
    """The package whose always-on instruction source this is, or None."""
    parts = segments(path)
    in_folder = len(parts) == 5 and parts[0] == "packages" and parts[2:4] == INSTRUCTIONS_FOLDER
    return parts[1] if in_folder and is_instruction(path) else None


def is_skill(path):
    return segments(path)[-1] == "SKILL.md"


def readme_package(path):
    """The package whose README this is, at the package's root, or None."""
    parts = segments(path)
    at_root = len(parts) == 3 and parts[0] == "packages" and parts[2] == "README.md"
    return parts[1] if at_root else None


def resolve(ref, packages):
    """The name of the package in this checkout that a dependency entry names,
    or None. `packages` holds the names of the packages with files the checks
    consider, so a stale or untracked folder doesn't resolve."""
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
    parts = segments(path)
    if len(parts) != 2 or parts[0] != "packages" or parts[1] in (".", ".."):
        return None
    return parts[1] if parts[1] in packages else None


def format_ref(ref):
    return ref if isinstance(ref, str) else yaml.safe_dump(ref, default_flow_style=True).strip()


# The checks


def check_yaml(root, files, results):
    for path in files:
        if not path.endswith((".yml", ".yaml")):
            continue
        try:
            for _ in yaml.safe_load_all(read_text(root / path)):
                pass
        except UNREADABLE as error:
            results.fail(path, f"YAML doesn't parse: {one_line(error)}")


def check_budget(root, files, results):
    sources = {}
    for path in files:
        package = instruction_package(path)
        if package:
            sources.setdefault(package, []).append(path)
    in_checkout = {segments(path)[1] for path in files
                   if segments(path)[0] == "packages" and len(segments(path)) > 2}
    for manifest in filter(is_profile, files):
        name = segments(manifest)[1]
        try:
            data = load_yaml(root, manifest)
        except UNREADABLE:
            results.report.append(f"{name}: not counted, because {manifest} doesn't parse")
            continue
        if not isinstance(data, dict):
            results.report.append(f"{name}: not counted, because {manifest} isn't a YAML mapping")
            results.fail(manifest, "isn't a YAML mapping")
            continue
        entries = apm_dependencies(data)
        if entries is None:
            results.report.append(f"{name}: not counted, because its dependencies.apm isn't a list")
            results.fail(manifest, "dependencies.apm isn't a list")
            continue
        packages = set()
        for ref in entries:
            package = resolve(ref, in_checkout)
            if package is None:
                results.fail(manifest, f"unresolved package reference {format_ref(ref)}: "
                                       f"the budget counts only packages in this checkout")
            else:
                packages.add(package)
        chars = 0
        for source in (path for package in packages for path in sources.get(package, [])):
            try:
                chars += len(read_text(root / source))
            except UnicodeDecodeError:
                pass  # The frontmatter check reports a source that isn't UTF-8.
        tokens = math.ceil(chars / 4)
        line = f"{name}: {tokens} estimated tokens of {ALWAYS_ON_BUDGET}"
        if tokens > ALWAYS_ON_BUDGET:
            line += f", over by {tokens - ALWAYS_ON_BUDGET}"
            results.fail(manifest, f"always-on instructions are over the budget ({line})")
        else:
            line += f", {ALWAYS_ON_BUDGET - tokens} to spare"
        results.report.append(line)


def check_packages(root, files, results):
    """Fail on always-on text the budget wouldn't count."""
    for path in files:
        parts = segments(path)
        if parts[0] != "packages":
            continue
        if len(parts) == 3 and parts[2] == "apm.yml":
            try:
                data = load_yaml(root, path)
            except UNREADABLE:
                continue
            entries = apm_dependencies(data) if isinstance(data, dict) else []
            if entries is None:
                results.fail(path, "dependencies.apm isn't a list")
            elif entries:
                results.fail(path, "a package can't depend on another package (ADR 0004), "
                                   "and the budget wouldn't count what it brings in")
        if is_instruction(path) and instruction_package(path) is None:
            results.fail(path, "instruction source outside <package>/.apm/instructions/, "
                               "where APM may deliver it but the budget doesn't count it")


def check_frontmatter(root, files, results):
    """Validate packaged skill and instruction sources, and reject applyTo in
    every instruction source."""
    for path in files:
        packaged = segments(path)[0] == "packages" and (is_skill(path) or is_instruction(path))
        if not (packaged or is_instruction(path)):
            continue
        try:
            data, duplicates = frontmatter(root, path)
        except NoFrontmatter as error:
            # An instruction with no frontmatter has no applyTo; only a
            # packaged source needs frontmatter.
            if packaged:
                results.fail(path, str(error))
            continue
        except FrontmatterError as error:
            # Whether it holds applyTo can't be told, so this fails anywhere.
            results.fail(path, str(error))
            continue
        except UnicodeDecodeError as error:
            results.fail(path, f"isn't UTF-8: {one_line(error)}")
            continue
        if is_instruction(path) and isinstance(data, dict) and "applyTo" in data:
            results.fail(path, "has an applyTo key: scoped instructions aren't used (ADR 0003)")
        if not packaged:
            continue
        if not isinstance(data, dict):
            results.fail(path, "frontmatter isn't a mapping")
            continue
        if duplicates:
            results.fail(path, f"duplicate frontmatter key '{duplicates[0]}'")
        description = data.get("description")
        if description is None or isinstance(description, str) and not description.strip():
            results.fail(path, "no description in its frontmatter")
        elif not isinstance(description, str):
            results.fail(path, "description isn't text")
        if is_skill(path):
            folder = segments(path)[-2]
            if data.get("name") != folder:
                results.fail(path, f"name {data.get('name')!r} doesn't match its folder {folder!r}")
            if not isinstance(data.get(USER_INVOKED, False), bool):
                results.fail(path, f"{USER_INVOKED} isn't true or false")


def check_readmes(root, files, results):
    """Fail when a package's README doesn't name, in backticks, each of the
    package's user-invoked skills."""
    readmes = {}
    for path in files:
        package = readme_package(path)
        if package is None:
            continue
        try:
            readmes[package] = (path, read_text(root / path))
        except UnicodeDecodeError as error:
            results.fail(path, f"isn't UTF-8: {one_line(error)}")
    for path in files:
        parts = segments(path)
        if parts[0] != "packages" or not is_skill(path) or parts[1] not in readmes:
            continue
        try:
            data, _ = frontmatter(root, path)
        except (FrontmatterError, UnicodeDecodeError):
            continue  # The frontmatter check reports it.
        if not isinstance(data, dict) or data.get(USER_INVOKED) is not True:
            continue
        name = parts[-2]
        readme, text = readmes[parts[1]]
        if f"`{name}`" not in text:
            results.fail(readme, f"doesn't name the user-invoked skill `{name}` in backticks")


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
    check_readmes(args.root, files, results)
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

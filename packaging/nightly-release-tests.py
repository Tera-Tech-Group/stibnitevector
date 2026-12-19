#!/usr/bin/env python3
"""Trust-closure checks for StibniteVector's own release workflow.

The storytold shared nightly producer, signer, dispatch workflow, and signing policy are not
part of this tree. Stable releases are `.github/workflows/release.yml`, which may bind the
repository `release` environment. No workflow may call storytold/craft-common-actions
`release.yml` or `nightly-release.yml`.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]

# Removed with the ArtCraft nightly pipeline. Restoring them would call the shared signer.
ABSENT_NIGHTLY = (
    ".github/workflows/nightly.yml",
    ".github/workflows/nightly-sign.yml",
    ".github/workflows/nightly-dispatch.yml",
    ".github/nightly-signing-policy.json",
)

# release.yml is the reviewed local release workflow. Other workflows must not bind an environment.
LOCAL_ENVIRONMENT_WORKFLOWS = {"release.yml"}
# Three platform jobs bind nothing on a dry-run. Publish binds `release` only when that job runs.
CONDITIONAL_RELEASE_ENVIRONMENT = (
    "${{ github.ref == 'refs/heads/release' && !(github.event_name == 'workflow_dispatch' && inputs.dry-run) && 'release' || '' }}"
)
REVIEWED_RELEASE_ENVIRONMENTS = {CONDITIONAL_RELEASE_ENVIRONMENT, "release"}
SHARED = "storytold/craft-common-actions/.github/workflows/"


def app_workflows():
    return {path.name: path.read_text() for path in sorted((ROOT / ".github/workflows").glob("*.y*ml"))}


PLAIN_KEY_FORBIDDEN_START = frozenset("'\"#{}[],:&*!|>%@`?-")
PLAIN_KEY_STOP = frozenset(":#,{}")


def _scan_double_quoted_key(text):
    idx = 1
    while idx < len(text):
        ch = text[idx]
        if ch == "\\":
            idx += 2
            continue
        if ch == '"':
            return idx + 1
        idx += 1
    return None


def _scan_single_quoted_key(text):
    idx = 1
    while idx < len(text):
        if text[idx] == "'":
            if idx + 1 < len(text) and text[idx + 1] == "'":
                idx += 2
                continue
            return idx + 1
        idx += 1
    return None


def _scan_plain_key(text):
    if text[0] == "-":
        if len(text) < 2 or text[1].isspace() or text[1] in ":#":
            return None
        idx = 2
    elif text[0].isspace() or text[0] in PLAIN_KEY_FORBIDDEN_START:
        return None
    else:
        idx = 1
    while idx < len(text) and text[idx] not in PLAIN_KEY_STOP:
        idx += 1
    return idx


def _match_workflow_key(text):
    """Parse one YAML mapping line into (raw_key, value) in linear time, or None."""
    if not text:
        return None
    if text[0] == '"':
        idx = _scan_double_quoted_key(text)
    elif text[0] == "'":
        idx = _scan_single_quoted_key(text)
    else:
        idx = _scan_plain_key(text)
    if idx is None:
        return None
    if text[0] in "\"'":
        while idx < len(text) and text[idx] in " \t":
            idx += 1
    if idx >= len(text) or text[idx] != ":":
        return None
    raw_key, rest = text[:idx], text[idx + 1:]
    if not rest:
        return raw_key, ""
    if rest[0] not in " \t":
        return None
    return raw_key, rest.lstrip(" \t")


def _workflow_key(text):
    text = text.rstrip()
    if text.startswith('"'):
        return None if "\\" in text else text[1:-1]
    if text.startswith("'"):
        return text[1:-1].replace("''", "'")
    return text


def _workflow_value(text):
    """A one-line scalar value without its comment and quotes; None when escaped or unterminated."""
    text = text.strip()
    if text.startswith('"'):
        quoted = re.match(r'"((?:[^"\\]|\\.)*)"\s*(?:#.*)?$', text)
        return None if quoted is None or "\\" in quoted.group(1) else quoted.group(1)
    if text.startswith("'"):
        quoted = re.match(r"'((?:[^']|'')*)'\s*(?:#.*)?$", text)
        return None if quoted is None else quoted.group(1).replace("''", "'")
    for idx, ch in enumerate(text):
        if ch == "#" and idx > 0 and text[idx - 1].isspace():
            return text[:idx].rstrip()
    return text


def _strip_comment(text):
    """(text without its comment, unterminated) using a quote-aware scan.

    As in YAML, a quote opens a quoted scalar only where a scalar starts (line start or after
    `:`, `-`, `,`, `{` or `[`), and a `#` starts a comment only outside quotes, at the start or
    after whitespace.
    """
    quote, index = None, 0
    while index < len(text):
        char = text[index]
        if quote == '"':
            if char == "\\":
                index += 2
                continue
            if char == '"':
                quote = None
        elif quote == "'":
            if char == "'":
                if text[index + 1:index + 2] == "'":
                    index += 2
                    continue
                quote = None
        elif char in "\"'" and text[:index].rstrip()[-1:] in ("", ":", "-", ",", "{", "["):
            quote = char
        elif char == "#" and (index == 0 or text[index - 1] in " \t"):
            return text[:index].rstrip(), False
        index += 1
    return text.rstrip(), quote is not None


FLOW_QUOTED = re.compile(r"\"(?:[^\"\\]|\\.)*\"|'(?:[^']|'')*'")
FLOW_FORBIDDEN_KEYS = {"environment", "uses"}


def workflow_entries(source):
    """Every mapping entry in a workflow, plus the YAML forms this reader refuses.

    A narrow reader, not a YAML parser (none ships with the runner's Python). Each entry is
    (line, key, value, multiline): plain, single- and double-quoted keys and one-line values in
    block and simple one-line flow mappings. Block scalar bodies are skipped, and an entry whose
    value is a block scalar or continues on the next lines is marked multiline. It refuses whatever
    could hide a key from it: escaped double-quoted keys, explicit `?` keys, merge keys, anchors,
    aliases, tags, tab indentation and nested or multi-line flow.
    """
    lines = source.splitlines()
    entries, refused, block = [], [], None

    def continues(index, indent):
        for follow in lines[index + 1:]:
            stripped = follow.strip()
            if not stripped or stripped.startswith("#"):
                continue
            deeper = len(follow) - len(follow.lstrip(" ")) > indent
            return deeper and not stripped.startswith("- ") and _match_workflow_key(stripped) is None
        return False

    for index, raw in enumerate(lines):
        number = index + 1
        stripped = raw.strip()
        indent = len(raw) - len(raw.lstrip(" "))
        if block is not None:
            if not stripped or indent > block:
                continue
            block = None
        if not stripped or stripped.startswith("#"):
            continue
        if "\t" in raw[:indent + 1]:
            refused.append(f"line {number}: tab indentation"); continue
        body, unterminated = _strip_comment(stripped)
        if unterminated:
            refused.append(f"line {number}: unterminated or multi-line quoted scalar"); continue
        if not body:
            continue
        while body.startswith("- "):
            body = body[2:].lstrip()
        if body == "?" or body.startswith("? "):
            refused.append(f"line {number}: explicit key"); continue
        match = _match_workflow_key(body)
        value = body
        if match is not None:
            key, value = _workflow_key(match[0]), match[1]
            if key is None:
                refused.append(f"line {number}: escaped double-quoted key"); continue
            if key == "<<":
                refused.append(f"line {number}: merge key"); continue
        plain = re.sub(r"\$\{\{.*?\}\}", "", value).strip()
        bare = re.sub(r"\"(?:[^\"\\]|\\.)*\"|'(?:[^']|'')*'", "''", plain)
        if re.match(r"[&*!]", plain):
            refused.append(f"line {number}: anchor, alias or tag")
        is_block = re.fullmatch(r"[|>][0-9+-]*", plain) is not None
        if match is not None:
            entries.append((number, key, _workflow_value(value),
                            is_block or ((value == "" or not is_block) and continues(index, indent))))
        if "{" in bare and bare != "{}":
            masked = re.fullmatch(r"\{([^{}\[\]]*)\}", FLOW_QUOTED.sub("''", value.strip()))
            flow = re.fullmatch(r"\{([^{}\[\]]*)\}", value.strip())
            if any(set(scalar[1:-1]) & set("#{}[],") for scalar in FLOW_QUOTED.findall(value)):
                refused.append(f"line {number}: flow mapping quoted scalar with # or flow punctuation")
            elif masked is None or flow is None:
                refused.append(f"line {number}: nested or multi-line flow mapping")
            else:
                # The masked text only proves the shape: a quoted key ("uses", 'environment') keeps
                # its identity, so the entries are read from the original mapping text, never ''.
                for item in flow.group(1).split(","):
                    entry = _match_workflow_key(item.strip())
                    key = _workflow_key(entry[0]) if entry else None
                    if key is None:
                        refused.append(f"line {number}: unreadable flow mapping entry")
                    elif key in FLOW_FORBIDDEN_KEYS:
                        refused.append(f"line {number}: {key} in a flow mapping (must be block style)")
                    else:
                        entries.append((number, key, _workflow_value(entry[1]), False))
        if match is not None and is_block:
            block = indent
    return entries, refused


def workflow_keys(source):
    """(line, key) for every mapping entry, plus the refused YAML forms."""
    entries, refused = workflow_entries(source)
    return [(number, key) for number, key, _, _ in entries], refused


SHARED_CALLEE = re.compile(r"storytold/craft-common-actions/\.github/workflows/([\w.-]+\.ya?ml)@(\S+)", re.IGNORECASE)
INSPECTED_KEYS = {"environment", "uses"}
SHARED_RELEASE_NAMES = {"release.yml", "release.yaml", "nightly-release.yml", "nightly-release.yaml"}


def trust_closure_problems(workflows):
    """Problems in the release trust closure; empty when this tree matches the reviewed release.

    Every key it inspects comes from workflow_entries(), never a regex over the raw text.
    `release.yml` may bind only the reviewed `release` environment values. Any other environment
    binding, and any call to the shared release or nightly-release workflow, is a problem.
    """
    problems = []
    for name, source in workflows.items():
        entries, refused = workflow_entries(source)
        problems.extend(name + " uses YAML the scan cannot read (" + reason + ")" for reason in refused)
        for number, key, value, multiline in entries:
            if key not in INSPECTED_KEYS:
                continue
            if key == "environment":
                if name not in LOCAL_ENVIRONMENT_WORKFLOWS:
                    problems.append(f"{name} binds an environment directly (line {number})")
                elif multiline or value not in REVIEWED_RELEASE_ENVIRONMENTS:
                    problems.append(f"{name} binds an unreviewed environment (line {number})")
                continue
            if value is None or multiline:
                problems.append(f"{name} has a uses value the scan cannot read (line {number})")
                continue
            callee = SHARED_CALLEE.fullmatch(value)
            if callee is None:
                if re.search(r"craft-common-actions", value, re.IGNORECASE) and re.search(
                    r"workflows/(nightly-)?release\.ya?ml", value, re.IGNORECASE
                ):
                    problems.append(f"{name} has an unrecognised shared release caller (line {number})")
                continue
            workflow = callee.group(1)
            if workflow.lower() in SHARED_RELEASE_NAMES:
                problems.append(name + " calls " + workflow + "@" + callee.group(2))
    return problems


class IsolatedReleaseSurface(unittest.TestCase):
    """The ArtCraft nightly signer stays out, and release.yml is the only environment binding."""

    def test_shared_nightly_workflows_and_policy_stay_absent(self):
        for relative in ABSENT_NIGHTLY:
            with self.subTest(path=relative):
                self.assertFalse((ROOT / relative).exists(), relative)

    def test_trust_closure_scan_passes_on_this_tree(self):
        self.assertEqual(trust_closure_problems(app_workflows()), [])

    def test_only_release_yml_binds_the_reviewed_environment(self):
        bindings = []
        for name, source in app_workflows().items():
            entries, refused = workflow_entries(source)
            self.assertEqual(refused, [], name)
            for _number, key, value, multiline in entries:
                if key == "environment":
                    bindings.append((name, value, multiline))
        self.assertEqual(
            bindings,
            [("release.yml", CONDITIONAL_RELEASE_ENVIRONMENT, False)] * 3 + [("release.yml", "release", False)],
        )


class ReleaseTrustClosure(unittest.TestCase):
    """The scanner refuses every other route into an environment or the shared signer."""

    def test_trust_closure_scan_refuses_each_route_into_an_environment(self):
        tree = app_workflows()
        bad = {
            "a workflow binds an environment": {**tree, "extra.yml": "jobs:\n  x:\n    runs-on: ubuntu-latest\n    environment: release\n"},
            "a double-quoted environment key": {**tree, "extra.yml": 'jobs:\n  x:\n    runs-on: ubuntu-latest\n    "environment": release\n'},
            "a single-quoted environment key": {**tree, "extra.yml": "jobs:\n  x:\n    runs-on: ubuntu-latest\n    'environment' : release\n"},
            "an environment mapping": {**tree, "extra.yml": "jobs:\n  x:\n    runs-on: ubuntu-latest\n    environment:\n      name: release\n"},
            "an environment in a flow mapping": {**tree, "extra.yml": "jobs:\n  x: {runs-on: ubuntu-latest, environment: release}\n"},
            "an escaped key": {**tree, "extra.yml": 'jobs:\n  x:\n    runs-on: ubuntu-latest\n    "environ\\u006dent": release\n'},
            "a merge key": {**tree, "extra.yml": "base: &b\n  runs-on: ubuntu-latest\njobs:\n  x:\n    <<: *b\n"},
            "an explicit key": {**tree, "extra.yml": "jobs:\n  x:\n    ? environment\n    : release\n"},
            "a nested flow mapping": {**tree, "extra.yml": "jobs:\n  x: {steps: [{run: a}]}\n"},
            "a double-quoted uses key copying the signer": {**tree, "extra.yml": 'jobs:\n  x:\n    "uses": ' + SHARED + "nightly-release.yml@" + "a" * 40 + "\n"},
            "a single-quoted uses key": {**tree, "extra.yml": "jobs:\n  x:\n    'uses': " + SHARED + "nightly-release.yml@" + "a" * 40 + "\n"},
            "a quoted uses value": {**tree, "extra.yml": 'jobs:\n  x:\n    uses: "' + SHARED + "nightly-release.yml@" + "a" * 40 + '"\n'},
            "uses in a flow mapping": {**tree, "extra.yml": "jobs:\n  x: {uses: " + SHARED + "nightly-release.yml@" + "a" * 40 + "}\n"},
            "a differently cased owner": {**tree, "extra.yml": "jobs:\n  x:\n    uses: Storytold/Craft-Common-Actions/.github/workflows/nightly-release.yml@" + "a" * 40 + "\n"},
            "a folded uses value": {**tree, "extra.yml": "jobs:\n  x:\n    uses: >-\n      " + SHARED + "nightly-release.yml@" + "a" * 40 + "\n"},
            "a continued uses value": {**tree, "extra.yml": "jobs:\n  x:\n    uses: " + SHARED + "\n      nightly-release.yml@" + "a" * 40 + "\n"},
            "a quoted second signer call": {**tree, "extra.yml": "jobs:\n  again:\n    \"uses\": " + SHARED + "nightly-release.yml@" + "a" * 40 + "\n"},
            "a hash inside a quoted flow scalar": {**tree, "extra.yml": 'jobs:\n  x: {name: "a} # b", runs-on: ubuntu-latest, environment: release, steps: []}\n'},
            "a single-quoted hash in a flow scalar": {**tree, "extra.yml": "jobs:\n  x: {name: 'a # b', runs-on: ubuntu-latest}\n"},
            "a comma inside a quoted flow scalar": {**tree, "extra.yml": 'jobs:\n  x: {name: "a, environment: release", runs-on: ubuntu-latest}\n'},
            "a bracket inside a quoted flow scalar": {**tree, "extra.yml": 'jobs:\n  x: {name: "[a]", runs-on: ubuntu-latest}\n'},
            "an unterminated quote": {**tree, "extra.yml": 'jobs:\n  x:\n    name: "a\n      b"\n    runs-on: ubuntu-latest\n'},
            "environment in any flow mapping": {**tree, "extra.yml": "jobs:\n  x:\n    runs-on: ubuntu-latest\n    with: {environment: release}\n"},
            "a double-quoted environment key in a flow mapping": {**tree, "extra.yml": 'jobs:\n  x:\n    runs-on: ubuntu-latest\n    with: {"environment": release}\n'},
            "a single-quoted environment key in a flow mapping": {**tree, "extra.yml": "jobs:\n  x:\n    runs-on: ubuntu-latest\n    with: {'environment': release}\n"},
            "a double-quoted uses key in a flow mapping": {**tree, "extra.yml": 'jobs:\n  x: {"uses": ' + SHARED + "nightly-release.yml@" + "a" * 40 + "}\n"},
            "uses in any flow mapping": {**tree, "extra.yml": "jobs:\n  x:\n    steps:\n      - {uses: actions/checkout@v4}\n"},
            "another caller of the signer": {**tree, "extra.yml": "jobs:\n  x:\n    uses: " + SHARED + "nightly-release.yml@" + "a" * 40 + "\n"},
            "a signer caller on a non-main branch or tag ref": {**tree, "extra.yml": "jobs:\n  x:\n    uses: " + SHARED + "nightly-release.yml@v1\n"},
            "a new stable release caller": {**tree, "extra.yml": "jobs:\n  x:\n    uses: " + SHARED + "release.yml@main\n"},
            "a stable caller on a branch or tag ref": {**tree, "extra.yml": "jobs:\n  x:\n    uses: " + SHARED + "release.yml@v1\n"},
            "release.yml binds an unreviewed environment": {
                **tree,
                "release.yml": tree["release.yml"].replace("    environment: release\n", "    environment: production\n", 1),
            },
        }
        for label, workflows in bad.items():
            with self.subTest(case=label):
                self.assertTrue(trust_closure_problems(workflows), label)

    def test_quoted_keys_in_a_flow_mapping_are_read_not_masked(self):
        entries, refused = workflow_entries('jobs:\n  x: {runs-on: ubuntu-latest, "name": build}\n')
        self.assertEqual(refused, [])
        self.assertIn((2, "name", "build", False), entries, "a quoted key keeps its identity")
        self.assertIn((2, "runs-on", "ubuntu-latest", False), entries)
        _, refused = workflow_entries("jobs:\n  x: {runs-on: ubuntu-latest, 'environment': release}\n")
        self.assertEqual(refused, ["line 2: environment in a flow mapping (must be block style)"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

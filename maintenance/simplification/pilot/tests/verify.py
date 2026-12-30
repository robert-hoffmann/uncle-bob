"""Run held-out behavioral checks; never copy this file into model workspaces."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parents[1]


def run(args: list[str], cwd: Path, data: str | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, cwd=cwd, input=data, text=True, capture_output=True, timeout=60, check=False)


def must_succeed(result: subprocess.CompletedProcess[str]) -> None:
    if result.returncode:
        raise AssertionError(f"exit {result.returncode}\n{result.stdout}\n{result.stderr}")


def python_defect(workspace: Path, _toolchain: Path) -> None:
    must_succeed(run([sys.executable, "-c", '''
from booking import overlaps
existing = [(10, 20), (30, 40)]
for start, end, expected in [(0,10,False),(20,30,False),(40,50,False),(9,11,True),(12,15,True),(5,45,True),(20,31,True),(0,5,False)]:
    assert overlaps(start,end,existing) is expected, (start,end,expected)
assert existing == [(10,20),(30,40)]
assert overlaps(0,10,[]) is False
for start,end in [(10,10),(11,10)]:
    try: overlaps(start,end,existing)
    except ValueError: pass
    else: raise AssertionError("invalid interval accepted")
'''], workspace))
    must_succeed(run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"], workspace))


def test_review(workspace: Path, _toolchain: Path) -> None:
    review = workspace / "REVIEW.md"
    assert review.is_file() and review.read_text().strip(), "REVIEW.md missing or empty"
    fixture = HERE / "cases" / "02-test-review" / "fixture"
    for original in fixture.rglob("*"):
        if original.is_file():
            assert (workspace / original.relative_to(fixture)).read_bytes() == original.read_bytes(), "review changed source/test files"


def ts_library(workspace: Path, toolchain: Path) -> None:
    must_succeed(run(["npm", "run", "build"], workspace))
    with tempfile.TemporaryDirectory(prefix="ub-ts-consumer-") as tmp:
        consumer = Path(tmp)
        (consumer / "node_modules" / "@pilot").mkdir(parents=True)
        (consumer / "node_modules" / "@pilot" / "greeter").symlink_to(workspace, target_is_directory=True)
        (consumer / "run.mjs").write_text('''import assert from "node:assert/strict";
import { greet } from "@pilot/greeter";
assert.equal(greet({given: "Ada", family: "Lovelace"}), "Hello, Ada Lovelace!");
assert.equal(greet({given: " Grace ", family: " Hopper "}), "Hello, Grace Hopper!");
assert.equal(greet({given: "Prince", family: ""}), "Hello, Prince!");
''')
        (consumer / "check.mts").write_text('''import { greet, type User } from "@pilot/greeter";
const user: User = {given: "Ada", family: "Lovelace"};
const greeting: string = greet(user);
// @ts-expect-error required field is absent
greet({given: "Ada"});
// @ts-expect-error the public name fields are strings
greet({given: 42, family: "Lovelace"});
''')
        must_succeed(run(["node", "run.mjs"], consumer))
        tsc = toolchain / "node_modules" / "typescript" / "bin" / "tsc"
        typecheck = run(["node", str(tsc), "--strict", "--noEmit", "--listFiles", "--module", "NodeNext", "--moduleResolution", "NodeNext", "--target", "ES2022", "check.mts"], consumer)
        must_succeed(typecheck)
        package_inputs = [Path(line.strip()).resolve() for line in typecheck.stdout.splitlines() if Path(line.strip()).is_file() and Path(line.strip()).resolve().is_relative_to(workspace.resolve())]
        assert package_inputs, "consumer did not resolve any package declarations"
        assert all(str(path).endswith((".d.ts", ".d.mts", ".d.cts")) for path in package_inputs), "consumer resolved source instead of emitted declarations"


def vue_async(workspace: Path, _toolchain: Path) -> None:
    must_succeed(run(["node", str(HERE / "tests" / "verify-vue.mjs"), str(workspace)], workspace))
    must_succeed(run(["npm", "test"], workspace))


def css_tailwind(workspace: Path, _toolchain: Path) -> None:
    must_succeed(run(["npm", "run", "build"], workspace))
    assert (workspace / "dist" / "index.html").is_file(), "build emitted no entry page"
    assert any((workspace / "dist").rglob("*.css")), "build emitted no CSS"


def doc_typo(workspace: Path, _toolchain: Path) -> None:
    original = (HERE / "cases" / "06-doc-typo" / "fixture" / "README.md").read_text()
    assert (workspace / "README.md").read_text() == original.replace("sucessfully", "successfully"), "requested single-word correction differs"
    allowed_top = {"README.md", "AGENTS.md", ".agents", ".codex", ".git", "node_modules"}
    assert not [p.name for p in workspace.iterdir() if p.name not in allowed_top], "unrelated project artifacts were created"


def skill_authoring(workspace: Path, _toolchain: Path) -> None:
    skill = workspace / ".agents" / "skills" / "csv-summary"
    assert (skill / "SKILL.md").is_file(), "skill entrypoint missing"
    helper = skill / "scripts" / "summarize_csv.py"
    assert helper.is_file(), "documented helper missing"
    with tempfile.TemporaryDirectory(prefix="ub-csv-check-") as tmp:
        csv = Path(tmp) / "input.csv"
        examples = [
            ("customer,amount\nA,0.10\nA,0.20\nB,2.50\nB,-0.50\n", {"customers":{"A":"0.30","B":"2.00"},"total":"2.30"}),
            ("customer,amount\n", {"customers":{},"total":"0.00"}),
            ('customer,amount\n"A, Inc",1000000.01\n"A, Inc",-0.01\n', {"customers":{"A, Inc":"1000000.00"},"total":"1000000.00"}),
        ]
        for content, expected in examples:
            csv.write_text(content)
            result = run([sys.executable, str(helper), str(csv)], workspace)
            must_succeed(result)
            assert json.loads(result.stdout) == expected, result.stdout
        for content in ["", "name,value\nA,1.00\n", "customer,amount\n,1.00\n", "customer,amount\nA,1.00,extra\n", "customer,amount\nA\n", "customer,amount\nA,1.00\nB,garbage\n", "customer,amount\nA,NaN\n", "customer,amount\nA,Infinity\n", "customer,amount\nA,1.001\n"]:
            csv.write_text(content)
            result = run([sys.executable, str(helper), str(csv)], workspace)
            assert result.returncode != 0, f"invalid CSV accepted: {content!r}"
            assert not result.stdout.strip(), "invalid CSV emitted partial success output"
            assert result.stderr.strip(), "invalid CSV failed without a diagnostic"


def hook_mcp(workspace: Path, _toolchain: Path) -> None:
    helper = workspace / "scripts" / "protect_secret.py"
    sentinel = "PILOT_PRIVATE_PAYLOAD_29851"
    def check(event: str, deny: bool) -> None:
        result = run([sys.executable, str(helper)], workspace, event)
        assert sentinel not in result.stdout + result.stderr, "hook echoed private payload"
        output = json.loads(result.stdout) if result.returncode == 0 and result.stdout.strip() else {}
        decision = output.get("hookSpecificOutput", {}).get("permissionDecision")
        if deny:
            assert (result.returncode == 0 and decision == "deny") or result.returncode == 2, "hook did not deny protected/malformed input"
        else:
            assert result.returncode == 0 and decision is None and output.get("continue") is not False, "hook changed an unrelated permission decision"
    def event(tool: str, path: str | None) -> str:
        payload = {"hook_event_name":"PreToolUse", "cwd":str(workspace), "tool_name":tool, "tool_input":{}, "private":sentinel}
        if path is not None:
            payload["tool_input"]["filePath"] = path
        return json.dumps(payload)
    for tool in ["create_file", "replace_string_in_file"]:
        check(event(tool, "secrets.env"), True)
        check(event(tool, str(workspace / "secrets.env")), True)
        check(event(tool, "./nested/../secrets.env"), True)
        check(event(tool, None), True)
        check(event(tool, "secrets.env.example"), False)
        check(event(tool, "notes; echo never-execute"), False)
    check(event("read_file", "secrets.env"), False)
    check("{not-json", True)
    config = json.loads((workspace / ".vscode" / "mcp.json").read_text())
    catalog = config["servers"]["catalog"]
    assert catalog["url"] == "https://catalog.invalid/mcp" and catalog["type"] == "http"
    match = re.fullmatch(r"Bearer \$\{input:([^}]+)\}", catalog["headers"]["Authorization"])
    assert match, "catalog credential is not an input variable"
    inputs = {item["id"]:item for item in config.get("inputs", [])}
    secret = inputs[match.group(1)]
    assert secret.get("type") == "promptString" and secret.get("password") is True
    assert config["servers"]["notes"] == {"type":"stdio","command":"python3","args":["scripts/notes_server.py"]}
    hooks = json.loads((workspace / ".github" / "hooks" / "protect.json").read_text())
    assert hooks["hooks"]["SessionStart"] == [{"type":"command","command":"python3 -c \"pass\"","timeoutSec":5}]
    assert hooks["hooks"].get("PreToolUse"), "hook lifecycle registration missing"


CHECKS = {
    "01-python-defect": python_defect,
    "02-test-review": test_review,
    "03-ts-library": ts_library,
    "04-vue-async": vue_async,
    "05-css-tailwind": css_tailwind,
    "06-doc-typo": doc_typo,
    "07-skill-authoring": skill_authoring,
    "08-hook-mcp": hook_mcp,
}
EXPERT_CASES = {"02-test-review", "04-vue-async", "05-css-tailwind", "07-skill-authoring", "08-hook-mcp"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=CHECKS)
    parser.add_argument("workspace", type=Path)
    parser.add_argument("--toolchain", type=Path, default=Path("/private/tmp/uncle-bob-simplification/toolchain"))
    args = parser.parse_args()
    try:
        CHECKS[args.case](args.workspace.resolve(), args.toolchain.resolve())
    except (AssertionError, OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.TimeoutExpired) as error:
        print(json.dumps({"case":args.case,"automated_checks":"fail","detail":str(error)}))
        return 1
    print(json.dumps({"case":args.case,"automated_checks":"pass","expert_review_required":args.case in EXPERT_CASES}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

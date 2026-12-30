"""Run the bounded, manually graded Astra pilot in fresh temporary projects.

This is maintenance tooling, not a downstream skill or an automatic acceptance gate.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import random
import shutil
import subprocess
import time

PILOT = Path(__file__).resolve().parent / "pilot"
REPO = Path(__file__).resolve().parents[2]
MODEL = "gpt-6-astra"
NEUTRAL = "# Fixture project\n\nComplete the requested change within this project. Preserve unrelated behavior.\n"


def digest_tree(root: Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(root.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts:
            digest.update(path.relative_to(root).as_posix().encode())
            digest.update(path.read_bytes())
    return digest.hexdigest()


def config_args() -> list[str]:
    # Per-invocation overrides only. Do not mutate user settings or relocate auth.
    system_skills = Path.home() / ".codex" / "skills"
    entries = [
        "{path=" + json.dumps(str(path)) + ",enabled=false}"
        for path in sorted(system_skills.rglob("SKILL.md"))
    ]
    values = [
        'model_reasoning_effort="medium"',
        "features.plugins=false",
        "features.apps=false",
        "features.hooks=false",
        "features.multi_agent=false",
        'web_search="live"',
        "skills.config=[" + ",".join(entries) + "]",
    ]
    return [arg for value in values for arg in ("-c", value)]


def prepare(root: Path) -> list[dict]:
    if root.exists():
        raise SystemExit(f"Refusing to overwrite prior pilot: {root}")
    root.mkdir(parents=True)
    baseline = root / "payloads" / "baseline"
    baseline.mkdir(parents=True)
    archive = root.parent / "baseline.tar"
    expected = "ace2b767c0dc54d1150e98e2a105acf1879ec090433f2d00138157190cdde657"
    if hashlib.sha256(archive.read_bytes()).hexdigest() != expected:
        raise SystemExit("Baseline archive differs from the recorded immutable copy")
    # The exact git-produced archive is hash-verified above; no shell parsing.
    subprocess.run(  # noqa: S603 - fixed argv, no shell
        [shutil.which("tar") or "/usr/bin/tar", "-xf", str(archive), "-C", str(baseline)],
        check=True,
    )
    lean = root / "payloads" / "candidate"
    shutil.copytree(
        REPO / ".agents" / "skills",
        lean / ".agents" / "skills",
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
    )
    cases = json.loads((PILOT / "cases.json").read_text())
    specs = [(case, treatment) for case in cases for treatment in ("baseline", "candidate", "none")]
    random.Random(20260922).shuffle(specs)  # noqa: S311 - reproducible ordering, not security
    runs = []
    for index, (case, treatment) in enumerate(specs, 1):
        run_id = f"run-{index:02d}"
        run_root = root / "runs" / run_id
        workspace = run_root / "workspace"
        shutil.copytree(
            PILOT / case["fixture"],
            workspace,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
        )
        (workspace / "AGENTS.md").write_text(NEUTRAL)
        if treatment != "none":
            payload = baseline if treatment == "baseline" else lean
            shutil.copytree(
                payload / ".agents" / "skills", workspace / ".agents" / "skills", dirs_exist_ok=True
            )
        toolchain = root.parent / "toolchain" / "node_modules"
        if (workspace / "package.json").exists():
            (workspace / "node_modules").symlink_to(toolchain, target_is_directory=True)
        prompt = (PILOT / case["task"]).read_text()
        (run_root / "task.md").write_text(prompt)
        runs.append({"id": run_id, "case": case["id"], "treatment": treatment})
    manifest = {
        "model_requested": MODEL,
        "effort": "medium",
        "timeout_seconds": 600,
        "fixture_sha256": digest_tree(PILOT),
        "baseline_payload_sha256": digest_tree(baseline),
        "candidate_payload_sha256": digest_tree(lean),
        "config_args": config_args(),
        "runs": runs,
    }
    (root / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    return runs


def run_one(root: Path, run: dict) -> dict:
    run_root = root / "runs" / run["id"]
    workspace = run_root / "workspace"
    args = [
        "codex",
        "exec",
        "--ignore-user-config",
        "--ephemeral",
        "--json",
        "--skip-git-repo-check",
        "-C",
        str(workspace),
        "-m",
        MODEL,
        "-s",
        "workspace-write",
        *config_args(),
        "-",
    ]
    (run_root / "command.json").write_text(json.dumps(args, indent=2))
    started = time.monotonic()
    env = os.environ.copy()
    env["RUST_LOG"] = "error"
    with (run_root / "events.jsonl").open("w") as out, (run_root / "stderr.log").open("w") as err:
        try:
            completed = subprocess.run(  # noqa: S603 - fixed argv, no shell
                args,
                input=(run_root / "task.md").read_text(),
                text=True,
                stdout=out,
                stderr=err,
                env=env,
                timeout=600,
                check=False,
            )
            status = completed.returncode
        except subprocess.TimeoutExpired:
            status = "timeout"
    usage = None
    final = ""
    calls = 0
    event_types = {}
    for line in (run_root / "events.jsonl").read_text().splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if event.get("type") == "turn.completed":
            usage = event.get("usage")
        if event.get("type") == "item.completed":
            item = event.get("item", {})
            kind = item.get("type", "unknown")
            event_types[kind] = event_types.get(kind, 0) + 1
            if kind == "agent_message":
                final = item.get("text", "")
            elif kind not in ("reasoning", "todo_list"):
                calls += 1
    result = {
        **run,
        "exit": status,
        "elapsed_seconds": round(time.monotonic() - started, 2),
        "usage": usage,
        "tool_items": calls,
        "item_types": event_types,
    }
    (run_root / "final.md").write_text(final)
    (run_root / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result), flush=True)
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--prepare", action="store_true")
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--only", nargs="*")
    args = parser.parse_args()
    if args.prepare:
        prepare(args.root)
    if args.run:
        runs = json.loads((args.root / "manifest.json").read_text())["runs"]
        if args.only:
            runs = [run for run in runs if run["id"] in args.only]
        if any((args.root / "runs" / run["id"] / "result.json").exists() for run in runs):
            raise SystemExit("Refusing to overwrite prior results; repeat in a fresh pilot root.")
        with ThreadPoolExecutor(max_workers=3) as executor:
            list(executor.map(lambda run: run_one(args.root, run), runs))


if __name__ == "__main__":
    main()

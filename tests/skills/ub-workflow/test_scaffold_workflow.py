from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


def find_repo_root() -> Path:
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "pyproject.toml").exists() and (candidate / ".agents").exists():
            return candidate
    msg = "Could not locate repository root for workflow tests"
    raise RuntimeError(msg)


PROJECT_ROOT = find_repo_root()
SCRIPT = PROJECT_ROOT / ".agents" / "skills" / "ub-workflow" / "scripts" / "scaffold_workflow.py"
CHECK_SCRIPT = (
    PROJECT_ROOT / ".agents" / "skills" / "ub-workflow" / "scripts" / "check_scaffold_placeholders.py"
)
PYTHON_BIN = sys.executable


def run_cmd(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        args,
        cwd=str(PROJECT_ROOT),
        text=True,
        capture_output=True,
        check=False,
    )


class ScaffoldWorkflowScriptTests(unittest.TestCase):
    def run_ok(self, args: list[str]) -> subprocess.CompletedProcess[str]:
        result = run_cmd(args)
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        return result

    def bootstrap_project(self, tmp_root: Path) -> tuple[Path, Path]:
        project_root = tmp_root / "project"
        ops_root = project_root / ".ub-workflows"
        self.run_ok([PYTHON_BIN, str(SCRIPT), "bootstrap", "--ops-root", str(ops_root)])
        return project_root, ops_root

    def create_wave(self, ops_root: Path, wave_id: str = "w01", slug: str = "onboarding") -> Path:
        result = self.run_ok(
            [PYTHON_BIN, str(SCRIPT), "create-wave", wave_id, slug, "--ops-root", str(ops_root)]
        )
        return Path(result.stdout.strip())

    def create_initiative(self, wave_root: Path, slug: str = "first-feature") -> Path:
        result = self.run_ok([PYTHON_BIN, str(SCRIPT), "create-initiative", str(wave_root), slug])
        return Path(result.stdout.strip()).parent

    def test_bootstrap_creates_modern_operations_root_and_source_atlas(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_root, ops_root = self.bootstrap_project(Path(tmp))

            self.assertTrue((ops_root / "AGENTS.md").exists())
            self.assertTrue((ops_root / "WORKFLOW_ATLAS.md").exists())
            self.assertTrue((ops_root / "SOURCE_PACK_ATLAS.md").exists())
            self.assertTrue((ops_root / "source-packs" / ".gitkeep").exists())
            self.assertTrue((ops_root / "waves" / ".gitkeep").exists())
            self.assertTrue((project_root / "SOURCE_ATLAS.md").exists())

            root_agents = (project_root / "AGENTS.md").read_text(encoding="utf-8")
            self.assertIn("BEGIN UB-WORKFLOW ROOT ROUTING", root_agents)
            self.assertIn(".ub-workflows/status.md", root_agents)

    def test_create_wave_and_initiative_outputs_normalized_layout(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            _, ops_root = self.bootstrap_project(Path(tmp))

            wave_root = self.create_wave(ops_root)
            initiative_root = self.create_initiative(wave_root)

            self.assertEqual(wave_root.name, "w01-onboarding")
            self.assertEqual(initiative_root.name, "i01-first-feature")
            self.assertFalse((ops_root / "waves" / ".gitkeep").exists())
            self.assertTrue((wave_root / "wave.md").exists())
            self.assertTrue((wave_root / "initiatives" / "i01-first-feature").exists())
            self.assertTrue((initiative_root / "initiative.md").exists())
            self.assertTrue((initiative_root / "roadmap.md").exists())
            self.assertTrue((initiative_root / "index.md").exists())
            self.assertTrue((initiative_root / "discoveries" / ".gitkeep").exists())
            self.assertTrue((initiative_root / "sprints" / ".gitkeep").exists())
            self.assertFalse((initiative_root / "sprint-template").exists())

            initiative = (initiative_root / "initiative.md").read_text(encoding="utf-8")
            self.assertIn("# Initiative: First Feature", initiative)
            self.assertIn("## Forecast And Appetite", initiative)

    def test_discovery_source_pack_and_sprint_commands_create_expected_artifacts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            _, ops_root = self.bootstrap_project(Path(tmp))
            wave_root = self.create_wave(ops_root)
            initiative_root = self.create_initiative(wave_root)

            discovery_result = self.run_ok(
                [PYTHON_BIN, str(SCRIPT), "create-discovery", str(initiative_root), "route-check"]
            )
            source_pack_result = self.run_ok(
                [
                    PYTHON_BIN,
                    str(SCRIPT),
                    "create-source-pack",
                    str(wave_root),
                    "research-note",
                    "--date",
                    "2026-05-29",
                ]
            )
            sprint_result = self.run_ok(
                [PYTHON_BIN, str(SCRIPT), "prepare-sprint", str(initiative_root), "alpha"]
            )

            discovery_path = Path(discovery_result.stdout.strip())
            source_pack_root = Path(source_pack_result.stdout.strip())
            sprint_root = Path(sprint_result.stdout.strip())

            self.assertEqual(discovery_path.name, "w01-i01-d01-route-check.md")
            self.assertTrue((source_pack_root / "00-readme.md").exists())
            self.assertEqual(source_pack_root.name, "2026-05-29-research-note")
            self.assertTrue((sprint_root / "sprint.md").exists())
            self.assertTrue((sprint_root / "decision-log.md").exists())
            self.assertTrue((sprint_root / "closeout.md").exists())
            self.assertTrue((sprint_root / "evidence" / "index.md").exists())
            self.assertTrue((sprint_root / "evidence" / ".gitignore").exists())

            sprint = (sprint_root / "sprint.md").read_text(encoding="utf-8")
            self.assertIn("# Sprint: Alpha", sprint)
            self.assertIn("Deliver alpha.", sprint)
            self.assertNotIn("REPLACE_SPRINT_TITLE", sprint)

    def test_prepare_sprint_all_materializes_unchecked_roadmap_candidates(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            _, ops_root = self.bootstrap_project(Path(tmp))
            wave_root = self.create_wave(ops_root)
            initiative_root = self.create_initiative(wave_root)
            (initiative_root / "roadmap.md").write_text(
                "# Initiative Roadmap\n\n"
                "## Adaptive Plan\n\n"
                "- [x] Already complete.\n"
                "- [ ] Alpha Slice\n"
                "- [ ] `Beta Slice`\n",
                encoding="utf-8",
            )

            result = self.run_ok(
                [PYTHON_BIN, str(SCRIPT), "prepare-sprint", str(initiative_root), "fallback", "--all"]
            )
            created = [Path(line) for line in result.stdout.splitlines() if line.strip()]

            self.assertEqual(len(created), 2)
            self.assertEqual(created[0].name, "w01-i01-s01-sprint-alpha-slice")
            self.assertEqual(created[1].name, "w01-i01-s02-sprint-beta-slice")
            self.assertIn("# Sprint: Alpha Slice", (created[0] / "sprint.md").read_text(encoding="utf-8"))
            self.assertIn("# Sprint: Beta Slice", (created[1] / "sprint.md").read_text(encoding="utf-8"))

    def test_archive_initiative_moves_wave_local_and_restores_gitkeep(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            _, ops_root = self.bootstrap_project(Path(tmp))
            wave_root = self.create_wave(ops_root)
            initiative_root = self.create_initiative(wave_root)

            result = self.run_ok([PYTHON_BIN, str(SCRIPT), "archive-initiative", str(initiative_root)])
            archive_root = Path(result.stdout.strip())

            self.assertFalse(initiative_root.exists())
            self.assertEqual(archive_root, wave_root / "archive" / "i01-first-feature")
            self.assertTrue((archive_root / "initiative.md").exists())
            self.assertTrue((wave_root / "initiatives" / ".gitkeep").exists())

    def test_placeholder_checker_fails_strict_for_unresolved_generated_artifacts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            _, ops_root = self.bootstrap_project(Path(tmp))
            wave_root = self.create_wave(ops_root)
            initiative_root = self.create_initiative(wave_root)
            self.run_ok([PYTHON_BIN, str(SCRIPT), "prepare-sprint", str(initiative_root), "alpha"])

            result = run_cmd([PYTHON_BIN, str(CHECK_SCRIPT), str(initiative_root), "--strict"])

            self.assertEqual(result.returncode, 1, msg=result.stdout + result.stderr)
            self.assertIn("placeholder summary:", result.stdout)
            self.assertIn("required", result.stdout)
            self.assertIn("sprints/w01-i01-s01-sprint-alpha/sprint.md", result.stdout)

    def test_placeholder_checker_ignores_code_fence_examples(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            workflow_root = Path(tmp) / "i01-placeholder-demo"
            workflow_root.mkdir(parents=True)
            (workflow_root / "initiative.md").write_text(
                "# Placeholder Demo\n\n"
                "```text\n"
                "REPLACE_OWNER\n"
                "Replace with sample prose.\n"
                "```\n",
                encoding="utf-8",
            )

            result = run_cmd([PYTHON_BIN, str(CHECK_SCRIPT), str(workflow_root), "--strict"])

            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            self.assertIn("no unresolved generated-artifact placeholders", result.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)

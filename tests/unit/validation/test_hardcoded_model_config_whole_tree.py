# SPDX-FileCopyrightText: 2025 OmniNode.ai Inc.
# SPDX-License-Identifier: MIT
"""The whole tracked tree passes the hardcoded-model-config guard (OMN-28401).

The guard ships in omnibase_core, so moving the core pin can widen its rules. This
test judges the whole tree with the locked core inside the test job, so such a move
fails CI Summary instead of landing with findings nobody sees.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

pytestmark = pytest.mark.unit

REPO_ROOT = Path(__file__).resolve().parents[3]
BASELINE = "config/hardcoded_model_config_baseline.yaml"
REQUIRED_CONTEXT = "hardcoded-model-config / hardcoded-model-config"
GUARD_MODULE = (
    "omnibase_core.validation.hardcoded_model_config.runtime_hardcoded_model_config"
)


def _guard(tree: Path, baseline: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", GUARD_MODULE, "--all", "--baseline", baseline],
        cwd=tree,
        capture_output=True,
        text=True,
        check=False,
    )


def test_whole_tree_has_no_finding_outside_the_baseline() -> None:
    result = _guard(REPO_ROOT, BASELINE)

    assert result.returncode == 0, result.stdout + result.stderr


def test_guard_refuses_a_planted_limit_literal(tmp_path: Path) -> None:
    """Positive control: the same invocation fails on one added limit literal."""
    (tmp_path / "planted.py").write_text(
        "def list_items(limit: int = 50) -> None:\n    ...\n", encoding="utf-8"
    )
    (tmp_path / "baseline.yaml").write_text(
        "schema_version: 1\nentries: []\n", encoding="utf-8"
    )
    git = shutil.which("git")
    assert git is not None
    subprocess.run([git, "init", "--quiet"], cwd=tmp_path, check=True)
    subprocess.run([git, "add", "--all"], cwd=tmp_path, check=True)

    result = _guard(tmp_path, "baseline.yaml")

    assert result.returncode == 1, result.stdout + result.stderr
    assert "planted.py:1:" in result.stdout


def test_required_checks_manifest_lists_the_guard_context() -> None:
    manifest = yaml.safe_load(
        (REPO_ROOT / ".github/required-checks.yaml").read_text(encoding="utf-8")
    )
    rows = [gate for gate in manifest["gates"] if gate["name"] == REQUIRED_CONTEXT]

    assert [(row["mode"], row["branch"]) for row in rows] == [("REQUIRED", "dev")]
    workflow = yaml.safe_load(
        (REPO_ROOT / ".github/workflows" / rows[0]["caller_workflow"]).read_text(
            encoding="utf-8"
        )
    )
    assert rows[0]["caller_job"] in workflow["jobs"]

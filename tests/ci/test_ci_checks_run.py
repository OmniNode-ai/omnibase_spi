# SPDX-FileCopyrightText: 2025 OmniNode.ai Inc.
# SPDX-License-Identifier: MIT
"""CI and pre-commit checks run their checker, and the SPI purity step can fail (OMN-28353).

``python -m`` on a module with no ``__main__`` block imports it, checks nothing and exits 0.
"""

from __future__ import annotations

import ast
import importlib.util
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[2]
WORKFLOWS = ROOT / ".github" / "workflows"


def _yaml(path: Path) -> Any:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _named_step(workflow: str, name: str) -> tuple[dict[str, Any], dict[str, Any]]:
    found = [
        (job, step)
        for job in _yaml(WORKFLOWS / workflow)["jobs"].values()
        for step in job.get("steps", [])
        if step.get("name") == name
    ]
    assert len(found) == 1, f"{workflow}: expected one step named {name!r}"
    return found[0]


def _module_and_args(command: str) -> tuple[str, list[str]]:
    tokens = command.split()
    index = tokens.index("-m") + 1
    return tokens[index], tokens[index + 1 :]


def _runs_as_main(module: str) -> bool:
    spec = importlib.util.find_spec(module)
    assert spec is not None, f"{module} does not resolve"
    assert spec.origin is not None, f"{module} has no source file"
    tree = ast.parse(Path(spec.origin).read_text(encoding="utf-8"))
    return any(
        isinstance(node, ast.If) and ast.unparse(node.test) == "__name__ == '__main__'"
        for node in tree.body
    )


def test_spi_steps_run() -> None:
    _, requirements = _named_step(
        "validate-validator-requirements.yml",
        "Enforce validator-requirements.yaml",
    )
    symmetry = [
        hook["entry"]
        for repo in _yaml(ROOT / ".pre-commit-config.yaml")["repos"]
        for hook in repo["hooks"]
        if hook["id"] == "normalization-symmetry"
    ]
    assert len(symmetry) == 1

    requirements_module, _ = _module_and_args(requirements["run"])
    symmetry_module, symmetry_args = _module_and_args(symmetry[0])
    for module in (requirements_module, symmetry_module):
        assert _runs_as_main(module), f"python -m {module} checks nothing"
    assert "src" in symmetry_args

    purity_job, purity = _named_step(
        "namespace-validation.yml", "Run SPI purity validation"
    )
    assert "continue-on-error" not in purity
    assert "continue-on-error" not in purity_job

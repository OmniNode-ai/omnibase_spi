# SPDX-FileCopyrightText: 2025 OmniNode.ai Inc.
# SPDX-License-Identifier: MIT
"""OMN-9050: the SPDX hook can reach the core `spdx` command.

omnibase-core 0.47.84 ships `spdx` but hides it unless
ONEX_CLI_SHOW_ALL_COMMANDS=1 is set; older locks have no such command.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_lock_pins_core_with_spdx_command() -> None:
    lock = (ROOT / "uv.lock").read_text(encoding="utf-8")
    m = re.search(r'name = "omnibase-core"\nversion = "(\d+)\.(\d+)\.(\d+)"', lock)
    assert m, "omnibase-core missing from uv.lock"
    assert tuple(int(g) for g in m.groups()) >= (0, 47, 84)


def test_spdx_hook_shows_hidden_core_commands() -> None:
    cfg = (ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8")
    entries = [
        line for line in cfg.splitlines() if "cli_commands spdx validate" in line
    ]
    assert entries, "spdx validate hook entry missing"
    assert all("ONEX_CLI_SHOW_ALL_COMMANDS=1" in line for line in entries)

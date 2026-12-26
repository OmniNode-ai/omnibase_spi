# SPDX-FileCopyrightText: 2025 OmniNode.ai Inc.
# SPDX-License-Identifier: MIT
"""The whole-tree guard tests at the path the OMN-28401 criteria name.

The tests stay in ``tests/unit/validation``: smart test selection falls back to
``tests/unit/`` for a lock-only core pin move and would not pick up ``tests/ci``.
"""

from __future__ import annotations

import pytest

from tests.unit.validation.test_hardcoded_model_config_whole_tree import (
    test_guard_refuses_a_planted_limit_literal,
    test_whole_tree_has_no_finding_outside_the_baseline,
)

pytestmark = pytest.mark.unit

__all__ = [
    "pytestmark",
    "test_guard_refuses_a_planted_limit_literal",
    "test_whole_tree_has_no_finding_outside_the_baseline",
]

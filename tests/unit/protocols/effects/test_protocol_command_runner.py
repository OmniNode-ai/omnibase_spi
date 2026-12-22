# SPDX-FileCopyrightText: 2025 OmniNode.ai Inc.
# SPDX-License-Identifier: MIT

"""Tests for ProtocolCommandRunner protocol."""

import inspect
import subprocess
from collections.abc import Sequence

import pytest

from omnibase_spi.protocols import ProtocolCommandRunner as PackageRunner
from omnibase_spi.protocols.effects import ProtocolCommandRunner as EffectModuleRunner
from omnibase_spi.protocols.effects.protocol_command_runner import (
    ProtocolCommandRunner as DirectModuleRunner,
)


@pytest.mark.unit
def test_three_import_paths_give_one_object() -> None:
    assert DirectModuleRunner is EffectModuleRunner
    assert DirectModuleRunner is PackageRunner


@pytest.mark.unit
def test_plain_function_with_matching_signature_passes_isinstance() -> None:
    def runner(
        args: Sequence[str],
        *,
        cwd: str | None,
        timeout: int,
    ) -> subprocess.CompletedProcess[str]:
        del cwd, timeout
        return subprocess.CompletedProcess(args=list(args), returncode=0)

    assert isinstance(runner, DirectModuleRunner)


@pytest.mark.unit
def test_object_does_not_pass_isinstance() -> None:
    assert not isinstance(object(), DirectModuleRunner)


@pytest.mark.unit
def test_call_signature_parameters() -> None:
    sig = inspect.signature(DirectModuleRunner.__call__)
    params = list(sig.parameters.keys())
    assert params == ["self", "args", "cwd", "timeout"]


@pytest.mark.unit
def test_cwd_and_timeout_are_keyword_only() -> None:
    sig = inspect.signature(DirectModuleRunner.__call__)
    assert sig.parameters["cwd"].kind is inspect.Parameter.KEYWORD_ONLY
    assert sig.parameters["timeout"].kind is inspect.Parameter.KEYWORD_ONLY


@pytest.mark.unit
def test_protocol_is_runtime_checkable() -> None:
    assert getattr(DirectModuleRunner, "_is_runtime_protocol", False) is True

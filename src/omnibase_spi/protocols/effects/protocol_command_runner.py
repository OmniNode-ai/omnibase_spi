# SPDX-FileCopyrightText: 2025 OmniNode.ai Inc.
# SPDX-License-Identifier: MIT

"""Protocol for running one command and reading its completed process.

A node that probes through a command takes a runner instead of starting a
process itself, so a test or a lab binding can swap it for a recorded one.
"""

from collections.abc import Sequence
from typing import ClassVar, Protocol, runtime_checkable


@runtime_checkable
class ProtocolCommandResult(Protocol):
    """What a finished command leaves behind.

    A ``subprocess.CompletedProcess[str]`` satisfies it.
    """

    @property
    def returncode(self) -> int:
        """Exit status of the command."""
        ...

    @property
    def stdout(self) -> str:
        """Captured standard output."""
        ...

    @property
    def stderr(self) -> str:
        """Captured standard error."""
        ...


@runtime_checkable
class ProtocolCommandRunner(Protocol):
    """One synchronous command run.

    A runner is an object that declares ``synchronous_execution = True`` and is
    callable; a bare function does not satisfy the protocol. The flag is read by
    the SPI validator to exempt the call from the async-by-default rule.
    ``isinstance`` does not check the call signature.
    """

    synchronous_execution: ClassVar[bool]

    def __call__(
        self,
        args: Sequence[str],
        *,
        cwd: str | None,
        timeout: int,
    ) -> ProtocolCommandResult:
        """Run ``args`` in ``cwd`` under ``timeout`` seconds and return the result."""
        ...


__all__ = ["ProtocolCommandResult", "ProtocolCommandRunner"]

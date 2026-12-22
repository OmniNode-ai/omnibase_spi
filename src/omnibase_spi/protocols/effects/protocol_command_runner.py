# SPDX-FileCopyrightText: 2025 OmniNode.ai Inc.
# SPDX-License-Identifier: MIT

"""Protocol for running one command and reading its completed process.

A node that probes through a command takes a runner instead of starting a
process itself, so a test or a lab binding can swap it for a recorded one.
"""

from collections.abc import Sequence
from typing import TYPE_CHECKING, Protocol, runtime_checkable

if TYPE_CHECKING:
    from subprocess import CompletedProcess


@runtime_checkable
class ProtocolCommandRunner(Protocol):
    """One synchronous command run.

    ``isinstance`` checks only that the object is callable, not its signature.
    """

    def __call__(
        self,
        args: Sequence[str],
        *,
        cwd: str | None,
        timeout: int,
    ) -> "CompletedProcess[str]":
        """Run ``args`` in ``cwd`` under ``timeout`` seconds and return the result."""
        ...


__all__ = ["ProtocolCommandRunner"]

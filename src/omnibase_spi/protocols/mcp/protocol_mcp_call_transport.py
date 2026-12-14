# SPDX-FileCopyrightText: 2025 OmniNode.ai Inc.
# SPDX-License-Identifier: MIT

"""MCP call transport protocol: the one-method seam of a generated adapter."""

from typing import Protocol, runtime_checkable


@runtime_checkable
class ProtocolMcpCallTransport(Protocol):
    """Calls one named tool on an MCP service and returns its text content.

    A generated adapter handler holds an implementation of this protocol and
    refuses a tool its contract does not list before calling it.
    """

    def call_tool(self, name: str, arguments: dict[str, object]) -> tuple[str, ...]:
        """Call the tool ``name`` with ``arguments``; return its text content."""
        ...


__all__ = ["ProtocolMcpCallTransport"]

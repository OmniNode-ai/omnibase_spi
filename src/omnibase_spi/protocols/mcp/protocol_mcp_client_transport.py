# SPDX-FileCopyrightText: 2025 OmniNode.ai Inc.
# SPDX-License-Identifier: MIT

"""MCP client transport protocol: the swappable wire under an MCP client."""

from typing import Protocol, runtime_checkable

from omnibase_core.models.mcp.model_mcp_client_request import ModelMCPClientRequest
from omnibase_core.models.mcp.model_mcp_client_response import ModelMCPClientResponse


@runtime_checkable
class ProtocolMcpClientTransport(Protocol):
    """Carries one MCP client request to a server and returns its response.

    A transport (streamable HTTP, stdio, SSE) satisfies this protocol; the
    client node names the protocol and never a transport library, so the
    transport is swapped without touching the node.
    """

    async def send(self, request: ModelMCPClientRequest) -> ModelMCPClientResponse:
        """Send one initialize, list_tools or call_tool request.

        Refusals and upstream failures are reported in the response outcome,
        not raised; a refused request sends nothing upstream.
        """
        ...


__all__ = ["ProtocolMcpClientTransport"]

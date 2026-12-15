# SPDX-FileCopyrightText: 2025 OmniNode.ai Inc.
# SPDX-License-Identifier: MIT
"""Unit tests for ProtocolMcpClientTransport and ProtocolMcpCallTransport."""

from __future__ import annotations

import inspect
import typing

import pytest

from omnibase_core.models.mcp.model_mcp_client_request import ModelMCPClientRequest
from omnibase_core.models.mcp.model_mcp_client_response import ModelMCPClientResponse
from omnibase_spi.protocols import mcp as mcp_protocols
from omnibase_spi.protocols.mcp.protocol_mcp_call_transport import (
    ProtocolMcpCallTransport,
)
from omnibase_spi.protocols.mcp.protocol_mcp_client_transport import (
    ProtocolMcpClientTransport,
)

pytestmark = pytest.mark.unit


def test_client_transport_send_is_async_and_typed() -> None:
    assert inspect.iscoroutinefunction(ProtocolMcpClientTransport.send)
    hints = typing.get_type_hints(ProtocolMcpClientTransport.send)
    assert hints["request"] is ModelMCPClientRequest
    assert hints["return"] is ModelMCPClientResponse


def test_call_transport_call_tool_is_sync_and_typed() -> None:
    assert not inspect.iscoroutinefunction(ProtocolMcpCallTransport.call_tool)
    hints = typing.get_type_hints(ProtocolMcpCallTransport.call_tool)
    assert hints["name"] is str
    assert hints["arguments"] == dict[str, object]
    assert hints["return"] == tuple[str, ...]


def test_conforming_fakes_pass_isinstance() -> None:
    class FakeClient:
        async def send(self, request: ModelMCPClientRequest) -> ModelMCPClientResponse:
            raise NotImplementedError

    class FakeCall:
        def call_tool(self, name: str, arguments: dict[str, object]) -> tuple[str, ...]:
            return (name,)

    assert isinstance(FakeClient(), ProtocolMcpClientTransport)
    assert isinstance(FakeCall(), ProtocolMcpCallTransport)


def test_class_missing_the_method_fails_isinstance() -> None:
    class Empty:
        pass

    assert not isinstance(Empty(), ProtocolMcpClientTransport)
    assert not isinstance(Empty(), ProtocolMcpCallTransport)


def test_both_protocols_are_exported_from_the_mcp_package() -> None:
    assert "ProtocolMcpClientTransport" in mcp_protocols.__all__
    assert "ProtocolMcpCallTransport" in mcp_protocols.__all__

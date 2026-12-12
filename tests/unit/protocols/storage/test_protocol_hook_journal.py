# SPDX-FileCopyrightText: 2025 OmniNode.ai Inc.
# SPDX-License-Identifier: MIT

"""ProtocolHookJournal is exported and a plain class with the four methods satisfies it."""

from collections.abc import Mapping, Sequence

from omnibase_core.types import JsonType
from omnibase_spi.protocols.storage import ProtocolHookJournal


class _Journal:
    def list_pending(
        self, limit: int | None = None
    ) -> Sequence[Mapping[str, JsonType]]:
        return []

    def ack(self, event_id: str) -> None:
        return None

    def quarantine(self, event_id: str, reason: str) -> None:
        return None

    def record_status(self, facts: Mapping[str, JsonType]) -> None:
        return None


class _NotAJournal:
    def list_pending(self, limit: int | None = None) -> list[object]:
        return []


def test_conforming_class_satisfies_the_protocol() -> None:
    assert isinstance(_Journal(), ProtocolHookJournal)


def test_class_missing_methods_does_not() -> None:
    assert not isinstance(_NotAJournal(), ProtocolHookJournal)

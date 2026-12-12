# SPDX-FileCopyrightText: 2025 OmniNode.ai Inc.
# SPDX-License-Identifier: MIT

"""Protocol for the hook-emit journal: the durable queue a hook writes before a bus publish.

A hook appends one record per event to the journal and returns; a drain reads the
pending records, publishes each one and acknowledges it. The journal is a different
store from an emit node's own spool, and a reader reaches it only through this protocol
so the drain never names a directory layout. A record is a JSON mapping with the keys
``event_id``, ``event_type``, ``payload``, ``correlation_id`` and ``queued_at`` (an ISO
8601 instant); pending records come back in journal order, oldest first.
"""

from collections.abc import Mapping, Sequence
from typing import Protocol, runtime_checkable

from omnibase_core.types import JsonType


@runtime_checkable
class ProtocolHookJournal(Protocol):
    """Read, acknowledge and set aside the pending records of a hook journal."""

    def list_pending(
        self, limit: int | None = None
    ) -> Sequence[Mapping[str, JsonType]]:
        """Pending records in journal order, at most ``limit`` of them when it is set."""
        ...

    def ack(self, event_id: str) -> None:
        """Remove a published record. Idempotent: an absent record is not an error."""
        ...

    def quarantine(self, event_id: str, reason: str) -> None:
        """Move a record out of the pending set, keeping ``reason`` beside it."""
        ...

    def record_status(self, facts: Mapping[str, JsonType]) -> None:
        """Record the facts of the latest drain cycle where a status reader finds them."""
        ...


__all__ = ["ProtocolHookJournal"]

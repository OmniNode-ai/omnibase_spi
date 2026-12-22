# SPDX-FileCopyrightText: 2025 OmniNode.ai Inc.
# SPDX-License-Identifier: MIT

"""Effect execution protocols for omnibase_spi.

This module defines effect execution interfaces for the ONEX kernel:

- ``ProtocolCommandResult``: what a finished command leaves behind
- ``ProtocolCommandRunner``: one synchronous command run
- ``ProtocolEffect``: synchronous effect boundary (ordering guarantee)
- ``ProtocolPrimitiveEffectExecutor``: async primitive effects (kernel dispatch)
- ``ProtocolGitHubPRPollerEffect``: GitHub PR triage state poller (internal issue)
- ``ProtocolGitHookEffect``: Git hook event emitter (internal issue)
- ``ProtocolGitRemote``: remote branch head read and leased push
- ``ProtocolLinearSnapshotEffect``: Linear workspace snapshot poller (internal issue)
"""

from omnibase_spi.protocols.effects.protocol_command_runner import (
    ProtocolCommandResult,
    ProtocolCommandRunner,
)
from omnibase_spi.protocols.effects.protocol_effect import ProtocolEffect
from omnibase_spi.protocols.effects.protocol_git_hook_effect import (
    ProtocolGitHookEffect,
)
from omnibase_spi.protocols.effects.protocol_git_remote import ProtocolGitRemote
from omnibase_spi.protocols.effects.protocol_github_pr_poller_effect import (
    ProtocolGitHubPRPollerEffect,
)
from omnibase_spi.protocols.effects.protocol_linear_snapshot_effect import (
    ProtocolLinearSnapshotEffect,
)
from omnibase_spi.protocols.effects.protocol_primitive_effect_executor import (
    LiteralEffectCategory,
    LiteralEffectId,
    ProtocolPrimitiveEffectExecutor,
)

__all__ = [
    "LiteralEffectCategory",
    "LiteralEffectId",
    "ProtocolCommandResult",
    "ProtocolCommandRunner",
    "ProtocolEffect",
    "ProtocolGitHookEffect",
    "ProtocolGitRemote",
    "ProtocolGitHubPRPollerEffect",
    "ProtocolLinearSnapshotEffect",
    "ProtocolPrimitiveEffectExecutor",
]

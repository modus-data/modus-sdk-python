"""Conversation types — re-exported from OpenAPI DTOs."""

from __future__ import annotations

from .._deprecation import warn_deprecated
from .._generated.models import (
    ConversationDto,
    ConversationListItemDto,
    ConversationMessageDto,
    ForkConversationDto,
    ForkConversationResponseDto,
)

Conversation = ConversationDto
ConversationListItem = ConversationListItemDto
Message = ConversationMessageDto
ForkConversationRequest = ForkConversationDto
ForkConversationResult = ForkConversationResponseDto


def conversation_scope_id(item: ConversationListItem) -> int | None:
    """Return scope id for a conversation list item, or None for direct Modus (id 0)."""
    return item.scope_id or None


def conversation_skill_id(item: ConversationListItem) -> int | None:
    """Deprecated. Use :func:`conversation_scope_id` instead.

    Preserves the legacy ``0`` sentinel for direct Modus chats (unlike
    :func:`conversation_scope_id`, which returns ``None`` for id ``0``).
    """
    warn_deprecated(old="conversation_skill_id", new="conversation_scope_id")
    return item.scope_id


__all__ = [
    "Conversation",
    "ConversationDto",
    "ConversationListItem",
    "ConversationListItemDto",
    "ConversationMessageDto",
    "Message",
    "ForkConversationRequest",
    "ForkConversationResult",
    "conversation_scope_id",
    "conversation_skill_id",
]

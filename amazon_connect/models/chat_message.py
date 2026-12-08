from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ChatMessage(SdkBaseModel):
    content_type: str = Field(alias="ContentType")
    """The type of the content. Supported types are text/plain, text/markdown, application/json, and
    application/vnd.amazonaws.connect.message.interactive.response."""

    content: str = Field(alias="Content")
    """The content of the chat message. Maximum of 16,384 bytes for all content types (text/plain, text/markdown,
    application/json, and application/vnd.amazonaws.connect.message.interactive.response). Some messaging channels
    enforce lower limits. For channel-specific message size limits, see Chat message size limits by channel in the
    Amazon Connect Customer Administrator Guide."""


class ChatMessageDict(TypedDict):
    content_type: str
    content: str

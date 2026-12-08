from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParticipantMessageRequest(SdkBaseModel):
    content_type: str = Field(alias="ContentType")
    """The type of the content. Possible types are text/plain, text/markdown, application/json, and
    application/vnd.amazonaws.connect.message.interactive.response. Supported types on the contact are configured
    through SupportedMessagingContentTypes on StartChatContact and StartOutboundChatContact. For Apple Messages for
    Business, SMS, and WhatsApp Business Messaging contacts, only text/plain is supported."""

    content: str = Field(alias="Content")
    """The content of the message. Maximum of 16,384 bytes for all content types (text/plain, text/markdown,
    application/json, and application/vnd.amazonaws.connect.message.interactive.response). Some messaging channels
    enforce lower limits. For channel-specific message size limits, see Chat message size limits by channel in the
    Amazon Connect Customer Administrator Guide."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class ParticipantMessageRequestDict(TypedDict):
    content_type: str
    content: str
    client_token: NotRequired[str]

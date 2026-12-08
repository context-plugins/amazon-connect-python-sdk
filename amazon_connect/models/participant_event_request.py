from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParticipantEventRequest(SdkBaseModel):
    content_type: str = Field(alias="ContentType")
    """The content type of the request. Supported types are: application/vnd.amazonaws.connect.event.typing
    application/vnd.amazonaws.connect.event.connection.acknowledged (is no longer maintained since December 31, 2024)
    application/vnd.amazonaws.connect.event.message.delivered application/vnd.amazonaws.connect.event.message.read"""

    content: Optional[str] = Field(default=UNSET, alias="Content")
    r"""The content of the event to be sent (for example, message text). For content related to message receipts, this
    is supported in the form of a JSON string. Sample Content:
    "{\"messageId\":\"11111111-aaaa-bbbb-cccc-EXAMPLE01234\"}"
    """

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class ParticipantEventRequestDict(TypedDict):
    content_type: str
    content: NotRequired[str]
    client_token: NotRequired[str]

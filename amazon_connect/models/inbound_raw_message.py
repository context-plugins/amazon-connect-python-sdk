from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InboundRawMessage(SdkBaseModel):
    subject: str = Field(alias="Subject")
    """The email subject."""

    body: str = Field(alias="Body")
    """The email message body."""

    content_type: str = Field(alias="ContentType")
    """Type of content, that is, text/plain or text/html."""

    headers: Optional[dict[str, str]] = Field(default=UNSET, alias="Headers")
    """Headers present in inbound email."""


class InboundRawMessageDict(TypedDict):
    subject: str
    body: str
    content_type: str
    headers: NotRequired[dict[str, str]]

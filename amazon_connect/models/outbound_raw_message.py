from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OutboundRawMessage(SdkBaseModel):
    subject: str = Field(alias="Subject")
    """The email subject."""

    body: str = Field(alias="Body")
    """The email message body."""

    content_type: str = Field(alias="ContentType")
    """Type of content, that is, text/plain or text/html."""


class OutboundRawMessageDict(TypedDict):
    subject: str
    body: str
    content_type: str

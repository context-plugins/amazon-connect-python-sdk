from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateOutboundRawMessage(SdkBaseModel):
    body: str = Field(alias="Body")
    """The email message body."""

    content_type: str = Field(alias="ContentType")
    """The content type of the email body. Valid values: text/plain – Plain text content. text/html – HTML-formatted
    content."""


class UpdateOutboundRawMessageDict(TypedDict):
    body: str
    content_type: str

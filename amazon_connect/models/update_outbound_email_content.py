from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .update_outbound_raw_message import UpdateOutboundRawMessage, UpdateOutboundRawMessageDict


class UpdateOutboundEmailContent(SdkBaseModel):
    message_source_type: Literal["RAW"] = Field(default="RAW", alias="MessageSourceType")
    """The message source type. The only supported value is RAW."""

    raw_message: UpdateOutboundRawMessage = Field(alias="RawMessage")


class UpdateOutboundEmailContentDict(TypedDict):
    message_source_type: Literal["RAW"]
    raw_message: UpdateOutboundRawMessageDict

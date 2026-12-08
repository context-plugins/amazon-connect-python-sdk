from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inbound_raw_message import InboundRawMessage, InboundRawMessageDict


class InboundEmailContent(SdkBaseModel):
    message_source_type: Literal["RAW"] = Field(default="RAW", alias="MessageSourceType")
    """The message source type, that is, RAW."""

    raw_message: Optional[InboundRawMessage] = Field(default=UNSET, alias="RawMessage")


class InboundEmailContentDict(TypedDict):
    message_source_type: Literal["RAW"]
    raw_message: NotRequired[InboundRawMessageDict]

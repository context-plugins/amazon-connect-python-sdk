from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.message_source_type import MessageSourceTypeOrStr
from .outbound_raw_message import OutboundRawMessage, OutboundRawMessageDict
from .templated_message_config import TemplatedMessageConfig, TemplatedMessageConfigDict


class OutboundEmailContent(SdkBaseModel):
    message_source_type: MessageSourceTypeOrStr = Field(alias="MessageSourceType")
    """The message source type, that is, RAW or TEMPLATE."""

    templated_message_config: Optional[TemplatedMessageConfig] = Field(default=UNSET, alias="TemplatedMessageConfig")
    raw_message: Optional[OutboundRawMessage] = Field(default=UNSET, alias="RawMessage")


class OutboundEmailContentDict(TypedDict):
    message_source_type: MessageSourceTypeOrStr
    templated_message_config: NotRequired[TemplatedMessageConfigDict]
    raw_message: NotRequired[OutboundRawMessageDict]

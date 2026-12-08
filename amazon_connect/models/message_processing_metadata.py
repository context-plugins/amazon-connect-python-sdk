from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.message_processing_status import MessageProcessingStatusOrStr


class MessageProcessingMetadata(SdkBaseModel):
    message_processing_status: Optional[MessageProcessingStatusOrStr] = Field(
        default=UNSET, alias="MessageProcessingStatus"
    )
    """The status of Message Processing for the message."""


class MessageProcessingMetadataDict(TypedDict):
    message_processing_status: NotRequired[MessageProcessingStatusOrStr]

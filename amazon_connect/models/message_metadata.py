from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.message_processing_status import MessageProcessingStatusOrStr
from .receipt import Receipt, ReceiptDict


class MessageMetadata(SdkBaseModel):
    message_id: Optional[str] = Field(default=UNSET, alias="MessageId")
    """The identifier of the message that contains the metadata information."""

    receipts: Optional[list[Receipt]] = Field(default=UNSET, alias="Receipts")
    """The list of receipt information for a message for different recipients."""

    message_processing_status: Optional[MessageProcessingStatusOrStr] = Field(
        default=UNSET, alias="MessageProcessingStatus"
    )
    """The status of Message Processing for the message."""


class MessageMetadataDict(TypedDict):
    message_id: NotRequired[str]
    receipts: NotRequired[list[ReceiptDict]]
    message_processing_status: NotRequired[MessageProcessingStatusOrStr]

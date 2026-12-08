from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Receipt(SdkBaseModel):
    delivered_timestamp: Optional[str] = Field(default=UNSET, alias="DeliveredTimestamp")
    """The time when the message was delivered to the recipient."""

    read_timestamp: Optional[str] = Field(default=UNSET, alias="ReadTimestamp")
    """The time when the message was read by the recipient."""

    recipient_participant_id: Optional[str] = Field(default=UNSET, alias="RecipientParticipantId")
    """The identifier of the recipient of the message."""


class ReceiptDict(TypedDict):
    delivered_timestamp: NotRequired[str]
    read_timestamp: NotRequired[str]
    recipient_participant_id: NotRequired[str]

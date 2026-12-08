from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disconnect_reason import DisconnectReason, DisconnectReasonDict


class ContactStopRequest(SdkBaseModel):
    contact_id: str = Field(alias="ContactId")
    """The ID of the contact."""

    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    disconnect_reason: Optional[DisconnectReason] = Field(default=UNSET, alias="DisconnectReason")


class ContactStopRequestDict(TypedDict):
    contact_id: str
    instance_id: str
    disconnect_reason: NotRequired[DisconnectReasonDict]

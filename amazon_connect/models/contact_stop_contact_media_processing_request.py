from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactStopContactMediaProcessingRequest(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    contact_id: Optional[str] = Field(default=UNSET, alias="ContactId")
    """The identifier of the contact."""


class ContactStopContactMediaProcessingRequestDict(TypedDict):
    instance_id: NotRequired[str]
    contact_id: NotRequired[str]

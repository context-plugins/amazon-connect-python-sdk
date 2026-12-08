from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ContactStopStreamingRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact. This is the identifier of the contact that is associated with the first
    interaction with the contact center."""

    streaming_id: str = Field(alias="StreamingId")
    """The identifier of the streaming configuration enabled."""


class ContactStopStreamingRequestDict(TypedDict):
    instance_id: str
    contact_id: str
    streaming_id: str

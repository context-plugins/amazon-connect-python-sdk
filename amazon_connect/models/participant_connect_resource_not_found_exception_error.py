from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_amazon_connect_service_participant_api import (
    ResourceTypeAmazonConnectServiceParticipantApiOrStr,
)


class ParticipantConnectResourceNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The identifier of the resource."""

    resource_type: Optional[ResourceTypeAmazonConnectServiceParticipantApiOrStr] = Field(
        default=UNSET, alias="ResourceType"
    )
    """The type of Connect Customer resource."""


class ParticipantConnectResourceNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeAmazonConnectServiceParticipantApiOrStr]

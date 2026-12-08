from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.resource_type import ResourceTypeOrStr


class FlowAssociationsRequest(SdkBaseModel):
    resource_id: str = Field(alias="ResourceId")
    """The identifier of the resource. Amazon Web Services End User Messaging SMS phone number ARN when using
    SMS_PHONE_NUMBER Amazon Web Services End User Messaging Social phone number ARN when using
    WHATSAPP_MESSAGING_PHONE_NUMBER"""

    flow_id: str = Field(alias="FlowId")
    """The identifier of the flow."""

    resource_type: ResourceTypeOrStr = Field(alias="ResourceType")
    """A valid resource type."""


class FlowAssociationsRequestDict(TypedDict):
    resource_id: str
    flow_id: str
    resource_type: ResourceTypeOrStr

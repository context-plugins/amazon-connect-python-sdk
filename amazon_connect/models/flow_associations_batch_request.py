from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_amazon_connect_service_operations_api import (
    ResourceTypeAmazonConnectServiceOperationsApiOrStr,
)


class FlowAssociationsBatchRequest(SdkBaseModel):
    resource_ids: list[str] = Field(alias="ResourceIds")
    """A list of resource identifiers to retrieve flow associations. Amazon Web Services End User Messaging SMS phone
    number ARN when using SMS_PHONE_NUMBER Amazon Web Services End User Messaging Social phone number ARN when using
    WHATSAPP_MESSAGING_PHONE_NUMBER"""

    resource_type: Optional[ResourceTypeAmazonConnectServiceOperationsApiOrStr] = Field(
        default=UNSET, alias="ResourceType"
    )
    """The type of resource association."""


class FlowAssociationsBatchRequestDict(TypedDict):
    resource_ids: list[str]
    resource_type: NotRequired[ResourceTypeAmazonConnectServiceOperationsApiOrStr]

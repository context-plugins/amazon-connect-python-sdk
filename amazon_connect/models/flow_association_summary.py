from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_amazon_connect_service_operations_api import (
    ResourceTypeAmazonConnectServiceOperationsApiOrStr,
)


class FlowAssociationSummary(SdkBaseModel):
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The identifier of the resource."""

    flow_id: Optional[str] = Field(default=UNSET, alias="FlowId")
    """The identifier of the flow."""

    resource_type: Optional[ResourceTypeAmazonConnectServiceOperationsApiOrStr] = Field(
        default=UNSET, alias="ResourceType"
    )
    """The type of resource association."""


class FlowAssociationSummaryDict(TypedDict):
    resource_id: NotRequired[str]
    flow_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeAmazonConnectServiceOperationsApiOrStr]

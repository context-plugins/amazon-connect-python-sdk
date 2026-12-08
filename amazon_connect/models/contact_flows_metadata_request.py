from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.contact_flow_state_amazon_connect_service_metadata_api import (
    ContactFlowStateAmazonConnectServiceMetadataApiOrStr,
)


class ContactFlowsMetadataRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the flow."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the flow."""

    contact_flow_state: Optional[ContactFlowStateAmazonConnectServiceMetadataApiOrStr] = Field(
        default=UNSET, alias="ContactFlowState"
    )
    """The state of flow."""


class ContactFlowsMetadataRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    contact_flow_state: NotRequired[ContactFlowStateAmazonConnectServiceMetadataApiOrStr]

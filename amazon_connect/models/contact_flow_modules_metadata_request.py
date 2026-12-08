from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_connect_service_metadata_api import StateAmazonConnectServiceMetadataApiOrStr


class ContactFlowModulesMetadataRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the flow module."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the flow module."""

    state: Optional[StateAmazonConnectServiceMetadataApiOrStr] = Field(default=UNSET, alias="State")
    """The state of flow module."""


class ContactFlowModulesMetadataRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    state: NotRequired[StateAmazonConnectServiceMetadataApiOrStr]

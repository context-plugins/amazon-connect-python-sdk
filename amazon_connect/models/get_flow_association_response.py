from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type import ResourceTypeOrStr


class GetFlowAssociationResponse(SdkBaseModel):
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The identifier of the resource."""

    flow_id: Optional[str] = Field(default=UNSET, alias="FlowId")
    """The identifier of the flow."""

    resource_type: Optional[ResourceTypeOrStr] = Field(default=UNSET, alias="ResourceType")
    """A valid resource type."""


class GetFlowAssociationResponseDict(TypedDict):
    resource_id: NotRequired[str]
    flow_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeOrStr]

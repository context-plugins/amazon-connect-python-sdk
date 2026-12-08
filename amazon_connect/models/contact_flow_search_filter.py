from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_flow_attribute_filter import ContactFlowAttributeFilter, ContactFlowAttributeFilterDict
from .control_plane_tag_filter import ControlPlaneTagFilter, ControlPlaneTagFilterDict


class ContactFlowSearchFilter(SdkBaseModel):
    tag_filter: Optional[ControlPlaneTagFilter] = Field(default=UNSET, alias="TagFilter")
    flow_attribute_filter: Optional[ContactFlowAttributeFilter] = Field(default=UNSET, alias="FlowAttributeFilter")


class ContactFlowSearchFilterDict(TypedDict):
    tag_filter: NotRequired[ControlPlaneTagFilterDict]
    flow_attribute_filter: NotRequired[ContactFlowAttributeFilterDict]

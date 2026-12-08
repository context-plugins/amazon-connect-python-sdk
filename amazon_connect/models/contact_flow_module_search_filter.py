from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .control_plane_tag_filter import ControlPlaneTagFilter, ControlPlaneTagFilterDict


class ContactFlowModuleSearchFilter(SdkBaseModel):
    tag_filter: Optional[ControlPlaneTagFilter] = Field(default=UNSET, alias="TagFilter")


class ContactFlowModuleSearchFilterDict(TypedDict):
    tag_filter: NotRequired[ControlPlaneTagFilterDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .control_plane_attribute_filter import ControlPlaneAttributeFilter, ControlPlaneAttributeFilterDict


class WorkspaceSearchFilter(SdkBaseModel):
    attribute_filter: Optional[ControlPlaneAttributeFilter] = Field(default=UNSET, alias="AttributeFilter")


class WorkspaceSearchFilterDict(TypedDict):
    attribute_filter: NotRequired[ControlPlaneAttributeFilterDict]

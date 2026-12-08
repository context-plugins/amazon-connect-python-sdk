from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .control_plane_attribute_filter import ControlPlaneAttributeFilter, ControlPlaneAttributeFilterDict


class UserHierarchyGroupSearchFilter(SdkBaseModel):
    attribute_filter: Optional[ControlPlaneAttributeFilter] = Field(default=UNSET, alias="AttributeFilter")


class UserHierarchyGroupSearchFilterDict(TypedDict):
    attribute_filter: NotRequired[ControlPlaneAttributeFilterDict]

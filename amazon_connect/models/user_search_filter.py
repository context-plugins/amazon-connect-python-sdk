from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .control_plane_tag_filter import ControlPlaneTagFilter, ControlPlaneTagFilterDict
from .control_plane_user_attribute_filter import ControlPlaneUserAttributeFilter, ControlPlaneUserAttributeFilterDict


class UserSearchFilter(SdkBaseModel):
    tag_filter: Optional[ControlPlaneTagFilter] = Field(default=UNSET, alias="TagFilter")
    user_attribute_filter: Optional[ControlPlaneUserAttributeFilter] = Field(default=UNSET, alias="UserAttributeFilter")


class UserSearchFilterDict(TypedDict):
    tag_filter: NotRequired[ControlPlaneTagFilterDict]
    user_attribute_filter: NotRequired[ControlPlaneUserAttributeFilterDict]

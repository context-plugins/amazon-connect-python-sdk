from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .control_plane_tag_filter import ControlPlaneTagFilter, ControlPlaneTagFilterDict


class QuickConnectSearchFilter(SdkBaseModel):
    tag_filter: Optional[ControlPlaneTagFilter] = Field(default=UNSET, alias="TagFilter")


class QuickConnectSearchFilterDict(TypedDict):
    tag_filter: NotRequired[ControlPlaneTagFilterDict]

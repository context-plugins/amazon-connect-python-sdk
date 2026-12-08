from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.include_amazon_connect_service_segment_definitions_api import (
    IncludeAmazonConnectServiceSegmentDefinitionsApiOrStr,
)
from .group import Group, GroupDict


class SegmentGroup(SdkBaseModel):
    groups: Optional[list[Group]] = Field(default=UNSET, alias="Groups")
    """Holds the list of groups within the segment definition."""

    include: Optional[IncludeAmazonConnectServiceSegmentDefinitionsApiOrStr] = Field(default=UNSET, alias="Include")
    """Defines whether to include or exclude the profiles that fit the segment criteria."""


class SegmentGroupDict(TypedDict):
    groups: NotRequired[list[GroupDict]]
    include: NotRequired[IncludeAmazonConnectServiceSegmentDefinitionsApiOrStr]

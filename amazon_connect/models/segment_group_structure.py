from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.include_amazon_connect_service_operations_api import IncludeAmazonConnectServiceOperationsApiOrStr
from .group import Group, GroupDict


class SegmentGroupStructure(SdkBaseModel):
    groups: Optional[list[Group]] = Field(default=UNSET, alias="Groups")
    """Holds the list of groups within the segment definition."""

    include: Optional[IncludeAmazonConnectServiceOperationsApiOrStr] = Field(default=UNSET, alias="Include")
    """Define whether to include or exclude the profiles that fit the segment criteria."""


class SegmentGroupStructureDict(TypedDict):
    groups: NotRequired[list[GroupDict]]
    include: NotRequired[IncludeAmazonConnectServiceOperationsApiOrStr]

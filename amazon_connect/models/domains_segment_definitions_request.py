from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .segment_group import SegmentGroup, SegmentGroupDict
from .segment_sort import SegmentSort, SegmentSortDict


class DomainsSegmentDefinitionsRequest(SdkBaseModel):
    display_name: str = Field(alias="DisplayName")
    """The display name of the segment definition."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the segment definition."""

    segment_groups: Optional[SegmentGroup] = Field(default=UNSET, alias="SegmentGroups")
    segment_sql_query: Optional[str] = Field(default=UNSET, alias="SegmentSqlQuery")
    """The segment SQL query."""

    segment_sort: Optional[SegmentSort] = Field(default=UNSET, alias="SegmentSort")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class DomainsSegmentDefinitionsRequestDict(TypedDict):
    display_name: str
    description: NotRequired[str]
    segment_groups: NotRequired[SegmentGroupDict]
    segment_sql_query: NotRequired[str]
    segment_sort: NotRequired[SegmentSortDict]
    tags: NotRequired[dict[str, str]]

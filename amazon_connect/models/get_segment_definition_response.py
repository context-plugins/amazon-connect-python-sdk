from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.segment_type_amazon_connect_service_segment_definitions_api import (
    SegmentTypeAmazonConnectServiceSegmentDefinitionsApiOrStr,
)
from .segment_group import SegmentGroup, SegmentGroupDict
from .segment_sort import SegmentSort, SegmentSortDict


class GetSegmentDefinitionResponse(SdkBaseModel):
    segment_definition_name: Optional[str] = Field(default=UNSET, alias="SegmentDefinitionName")
    """The name of the segment definition."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of the segment definition."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the segment definition."""

    segment_groups: Optional[SegmentGroup] = Field(default=UNSET, alias="SegmentGroups")
    segment_sort: Optional[SegmentSort] = Field(default=UNSET, alias="SegmentSort")
    segment_definition_arn: str = Field(alias="SegmentDefinitionArn")
    """The arn of the segment definition."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp of when the segment definition was created."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""

    segment_sql_query: Optional[str] = Field(default=UNSET, alias="SegmentSqlQuery")
    """The segment SQL query."""

    segment_type: Optional[SegmentTypeAmazonConnectServiceSegmentDefinitionsApiOrStr] = Field(
        default=UNSET, alias="SegmentType"
    )
    """The segment type. Classic : Segments created using traditional SegmentGroup structure Enhanced : Segments created
    using SQL queries"""


class GetSegmentDefinitionResponseDict(TypedDict):
    segment_definition_name: NotRequired[str]
    display_name: NotRequired[str]
    description: NotRequired[str]
    segment_groups: NotRequired[SegmentGroupDict]
    segment_sort: NotRequired[SegmentSortDict]
    segment_definition_arn: str
    created_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
    segment_sql_query: NotRequired[str]
    segment_type: NotRequired[SegmentTypeAmazonConnectServiceSegmentDefinitionsApiOrStr]

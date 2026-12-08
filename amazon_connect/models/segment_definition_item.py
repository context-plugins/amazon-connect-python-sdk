from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.segment_type_amazon_connect_service_segment_definitions_api import (
    SegmentTypeAmazonConnectServiceSegmentDefinitionsApiOrStr,
)


class SegmentDefinitionItem(SdkBaseModel):
    segment_definition_name: Optional[str] = Field(default=UNSET, alias="SegmentDefinitionName")
    """Name of the segment definition."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """Display name of the segment definition."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the segment definition."""

    segment_definition_arn: Optional[str] = Field(default=UNSET, alias="SegmentDefinitionArn")
    """The arn of the segment definition."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """When the segment definition was created."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags belonging to the segment definition."""

    segment_type: Optional[SegmentTypeAmazonConnectServiceSegmentDefinitionsApiOrStr] = Field(
        default=UNSET, alias="SegmentType"
    )
    """The segment type. Classic : Segments created using traditional SegmentGroup structure Enhanced : Segments created
    using SQL queries"""


class SegmentDefinitionItemDict(TypedDict):
    segment_definition_name: NotRequired[str]
    display_name: NotRequired[str]
    description: NotRequired[str]
    segment_definition_arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
    segment_type: NotRequired[SegmentTypeAmazonConnectServiceSegmentDefinitionsApiOrStr]

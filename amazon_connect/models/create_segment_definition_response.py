from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CreateSegmentDefinitionResponse(SdkBaseModel):
    segment_definition_name: str = Field(alias="SegmentDefinitionName")
    """The name of the segment definition."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of the segment definition."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the segment definition."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp of when the segment definition was created."""

    segment_definition_arn: Optional[str] = Field(default=UNSET, alias="SegmentDefinitionArn")
    """The arn of the segment definition."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class CreateSegmentDefinitionResponseDict(TypedDict):
    segment_definition_name: str
    display_name: NotRequired[str]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    segment_definition_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]

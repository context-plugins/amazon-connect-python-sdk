from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SourceSegment(SdkBaseModel):
    segment_definition_name: Optional[str] = Field(default=UNSET, alias="SegmentDefinitionName")
    """The unique name of the segment definition."""


class SourceSegmentDict(TypedDict):
    segment_definition_name: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .segment_definition_item import SegmentDefinitionItem, SegmentDefinitionItemDict


class ListSegmentDefinitionsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token from the previous call."""

    items: Optional[list[SegmentDefinitionItem]] = Field(default=UNSET, alias="Items")
    """List of segment definitions."""


class ListSegmentDefinitionsResponseDict(TypedDict):
    next_token: NotRequired[str]
    items: NotRequired[list[SegmentDefinitionItemDict]]

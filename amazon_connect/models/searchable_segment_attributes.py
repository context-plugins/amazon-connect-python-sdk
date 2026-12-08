from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.match_type_searchable_segment_attributes import MatchTypeSearchableSegmentAttributesOrStr
from .searchable_segment_attributes_criteria import (
    SearchableSegmentAttributesCriteria,
    SearchableSegmentAttributesCriteriaDict,
)


class SearchableSegmentAttributes(SdkBaseModel):
    criteria: list[SearchableSegmentAttributesCriteria] = Field(alias="Criteria")
    """The list of criteria based on searchable segment attributes."""

    match_type: Optional[MatchTypeSearchableSegmentAttributesOrStr] = Field(default=UNSET, alias="MatchType")
    """The match type combining search criteria using multiple searchable segment attributes."""


class SearchableSegmentAttributesDict(TypedDict):
    criteria: list[SearchableSegmentAttributesCriteriaDict]
    match_type: NotRequired[MatchTypeSearchableSegmentAttributesOrStr]

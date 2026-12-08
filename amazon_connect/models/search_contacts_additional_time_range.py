from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.match_type_search_contacts_additional_time_range import MatchTypeSearchContactsAdditionalTimeRangeOrStr
from .search_contacts_additional_time_range_criteria import (
    SearchContactsAdditionalTimeRangeCriteria,
    SearchContactsAdditionalTimeRangeCriteriaDict,
)


class SearchContactsAdditionalTimeRange(SdkBaseModel):
    criteria: list[SearchContactsAdditionalTimeRangeCriteria] = Field(alias="Criteria")
    """List of criteria of the time range to additionally filter on."""

    match_type: MatchTypeSearchContactsAdditionalTimeRangeOrStr = Field(alias="MatchType")
    """The match type combining multiple time range filters."""


class SearchContactsAdditionalTimeRangeDict(TypedDict):
    criteria: list[SearchContactsAdditionalTimeRangeCriteriaDict]
    match_type: MatchTypeSearchContactsAdditionalTimeRangeOrStr

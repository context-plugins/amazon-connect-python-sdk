from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .search_contacts_time_range import SearchContactsTimeRange, SearchContactsTimeRangeDict
from .search_contacts_timestamp_condition import SearchContactsTimestampCondition, SearchContactsTimestampConditionDict


class SearchContactsAdditionalTimeRangeCriteria(SdkBaseModel):
    time_range: Optional[SearchContactsTimeRange] = Field(default=UNSET, alias="TimeRange")
    timestamp_condition: Optional[SearchContactsTimestampCondition] = Field(default=UNSET, alias="TimestampCondition")


class SearchContactsAdditionalTimeRangeCriteriaDict(TypedDict):
    time_range: NotRequired[SearchContactsTimeRangeDict]
    timestamp_condition: NotRequired[SearchContactsTimestampConditionDict]

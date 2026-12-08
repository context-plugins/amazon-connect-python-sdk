from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.type_search_contacts_time_range import TypeSearchContactsTimeRangeOrStr


class SearchContactsTimeRange(SdkBaseModel):
    type_: TypeSearchContactsTimeRangeOrStr = Field(alias="Type")
    """The type of timestamp to search."""

    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The start time of the time range."""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The end time of the time range."""


class SearchContactsTimeRangeDict(TypedDict):
    type_: TypeSearchContactsTimeRangeOrStr
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .profile_history_record import ProfileHistoryRecord, ProfileHistoryRecordDict


class ListProfileHistoryRecordsResponse(SdkBaseModel):
    profile_history_records: Optional[list[ProfileHistoryRecord]] = Field(default=UNSET, alias="ProfileHistoryRecords")
    """The list of profile history records."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListProfileHistoryRecordsResponseDict(TypedDict):
    profile_history_records: NotRequired[list[ProfileHistoryRecordDict]]
    next_token: NotRequired[str]

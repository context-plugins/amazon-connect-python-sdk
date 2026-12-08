from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.query_result import QueryResultOrStr
from .profile import Profile, ProfileDict


class ProfileQueryResult(SdkBaseModel):
    profile_id: str = Field(alias="ProfileId")
    """The profile id the result belongs to."""

    query_result: QueryResultOrStr = Field(alias="QueryResult")
    """Describes whether the profile was absent or present in the segment."""

    profile: Optional[Profile] = Field(default=UNSET, alias="Profile")


class ProfileQueryResultDict(TypedDict):
    profile_id: str
    query_result: QueryResultOrStr
    profile: NotRequired[ProfileDict]

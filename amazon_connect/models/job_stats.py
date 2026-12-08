from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobStats(SdkBaseModel):
    number_of_profiles_reviewed: Optional[int] = Field(default=UNSET, alias="NumberOfProfilesReviewed")
    """The number of profiles reviewed."""

    number_of_matches_found: Optional[int] = Field(default=UNSET, alias="NumberOfMatchesFound")
    """The number of matches found."""

    number_of_merges_done: Optional[int] = Field(default=UNSET, alias="NumberOfMergesDone")
    """The number of merges completed."""


class JobStatsDict(TypedDict):
    number_of_profiles_reviewed: NotRequired[int]
    number_of_matches_found: NotRequired[int]
    number_of_merges_done: NotRequired[int]

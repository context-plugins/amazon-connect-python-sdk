from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAutoMergingPreviewResponse(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """The unique name of the domain."""

    number_of_matches_in_sample: Optional[int] = Field(default=UNSET, alias="NumberOfMatchesInSample")
    """The number of match groups in the domain that have been reviewed in this preview dry run."""

    number_of_profiles_in_sample: Optional[int] = Field(default=UNSET, alias="NumberOfProfilesInSample")
    """The number of profiles found in this preview dry run."""

    number_of_profiles_will_be_merged: Optional[int] = Field(default=UNSET, alias="NumberOfProfilesWillBeMerged")
    """The number of profiles that would be merged if this wasn't a preview dry run."""


class GetAutoMergingPreviewResponseDict(TypedDict):
    domain_name: str
    number_of_matches_in_sample: NotRequired[int]
    number_of_profiles_in_sample: NotRequired[int]
    number_of_profiles_will_be_merged: NotRequired[int]

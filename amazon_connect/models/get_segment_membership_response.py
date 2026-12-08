from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .profile_query_failures import ProfileQueryFailures, ProfileQueryFailuresDict
from .profile_query_result import ProfileQueryResult, ProfileQueryResultDict


class GetSegmentMembershipResponse(SdkBaseModel):
    segment_definition_name: Optional[str] = Field(default=UNSET, alias="SegmentDefinitionName")
    """The unique name of the segment definition."""

    profiles: Optional[list[ProfileQueryResult]] = Field(default=UNSET, alias="Profiles")
    """An array of maps where each contains a response per profile requested."""

    failures: Optional[list[ProfileQueryFailures]] = Field(default=UNSET, alias="Failures")
    """An array of maps where each contains a response per profile failed for the request."""

    last_computed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastComputedAt")
    """The timestamp indicating when the segment membership was last computed or updated."""


class GetSegmentMembershipResponseDict(TypedDict):
    segment_definition_name: NotRequired[str]
    profiles: NotRequired[list[ProfileQueryResultDict]]
    failures: NotRequired[list[ProfileQueryFailuresDict]]
    last_computed_at: NotRequired[RFC3339DateTime]

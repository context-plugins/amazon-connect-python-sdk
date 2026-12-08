from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.match_type_amazon_connect_service_operations_api import MatchTypeAmazonConnectServiceOperationsApiOrStr


class GetSimilarProfilesResponse(SdkBaseModel):
    profile_ids: Optional[list[str]] = Field(default=UNSET, alias="ProfileIds")
    """Set of profileIds that belong to the same matching group."""

    match_id: Optional[str] = Field(default=UNSET, alias="MatchId")
    """The string matchId that the similar profiles belong to."""

    match_type: Optional[MatchTypeAmazonConnectServiceOperationsApiOrStr] = Field(default=UNSET, alias="MatchType")
    """Specify the type of matching to get similar profiles for."""

    rule_level: Optional[int] = Field(default=UNSET, alias="RuleLevel")
    """The integer rule level that the profiles matched on."""

    confidence_score: Optional[float] = Field(default=UNSET, alias="ConfidenceScore")
    """It only has value when the MatchType is ML_BASED_MATCHING.A number between 0 and 1, where a higher score means
    higher similarity. Examining match confidence scores lets you distinguish between groups of similar records in which
    the system is highly confident (which you may decide to merge), groups of similar records about which the system is
    uncertain (which you may decide to have reviewed by a human), and groups of similar records that the system deems to
    be unlikely (which you may decide to reject). Given confidence scores vary as per the data input, it should not be
    used as an absolute meas"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token from the previous GetSimilarProfiles API call."""


class GetSimilarProfilesResponseDict(TypedDict):
    profile_ids: NotRequired[list[str]]
    match_id: NotRequired[str]
    match_type: NotRequired[MatchTypeAmazonConnectServiceOperationsApiOrStr]
    rule_level: NotRequired[int]
    confidence_score: NotRequired[float]
    next_token: NotRequired[str]

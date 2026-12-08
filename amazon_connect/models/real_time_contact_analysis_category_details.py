from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .real_time_contact_analysis_point_of_interest import (
    RealTimeContactAnalysisPointOfInterest,
    RealTimeContactAnalysisPointOfInterestDict,
)


class RealTimeContactAnalysisCategoryDetails(SdkBaseModel):
    rule_id: Optional[str] = Field(default=UNSET, alias="RuleId")
    """The unique identifier of the rule that created the matched category."""

    points_of_interest: list[RealTimeContactAnalysisPointOfInterest] = Field(alias="PointsOfInterest")
    """List of PointOfInterest - objects describing a single match of a rule."""


class RealTimeContactAnalysisCategoryDetailsDict(TypedDict):
    rule_id: NotRequired[str]
    points_of_interest: list[RealTimeContactAnalysisPointOfInterestDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .point_of_interest import PointOfInterest, PointOfInterestDict


class CategoryDetails(SdkBaseModel):
    points_of_interest: list[PointOfInterest] = Field(alias="PointsOfInterest")
    """The section of audio where the category rule was detected."""

    rule_id: Optional[str] = Field(default=UNSET, alias="RuleId")
    """The unique identifier of the rule that created the matched category."""


class CategoryDetailsDict(TypedDict):
    points_of_interest: list[PointOfInterestDict]
    rule_id: NotRequired[str]

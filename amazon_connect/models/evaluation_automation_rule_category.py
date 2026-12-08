from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.condition import ConditionOrStr
from .evaluation_transcript_point_of_interest import (
    EvaluationTranscriptPointOfInterest,
    EvaluationTranscriptPointOfInterestDict,
)


class EvaluationAutomationRuleCategory(SdkBaseModel):
    category: str = Field(alias="Category")
    """A category label."""

    condition: ConditionOrStr = Field(alias="Condition")
    """An automation condition for a Contact Lens category."""

    points_of_interest: Optional[list[EvaluationTranscriptPointOfInterest]] = Field(
        default=UNSET, alias="PointsOfInterest"
    )
    """A point of interest in a contact transcript that indicates match of condition."""


class EvaluationAutomationRuleCategoryDict(TypedDict):
    category: str
    condition: ConditionOrStr
    points_of_interest: NotRequired[list[EvaluationTranscriptPointOfInterestDict]]

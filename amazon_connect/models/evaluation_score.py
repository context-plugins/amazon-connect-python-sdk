from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.performance_category import PerformanceCategoryOrStr


class EvaluationScore(SdkBaseModel):
    percentage: Optional[float] = Field(default=UNSET, alias="Percentage")
    """The score percentage for an item in a contact evaluation."""

    not_applicable: Optional[bool] = Field(default=UNSET, alias="NotApplicable")
    """The flag to mark the item as not applicable for scoring."""

    automatic_fail: Optional[bool] = Field(default=UNSET, alias="AutomaticFail")
    """The flag that marks the item as automatic fail. If the item or a child item gets an automatic fail answer, this
    flag will be true."""

    applied_weight: Optional[float] = Field(default=UNSET, alias="AppliedWeight")
    """Weight applied to this evaluation score."""

    earned_points: Optional[int] = Field(default=UNSET, alias="EarnedPoints")
    """The points earned for the item."""

    max_base_point: Optional[int] = Field(default=UNSET, alias="MaxBasePoint")
    """The maximum base points possible for the item."""

    performance_category: Optional[PerformanceCategoryOrStr] = Field(default=UNSET, alias="PerformanceCategory")
    """The performance category for the score."""


class EvaluationScoreDict(TypedDict):
    percentage: NotRequired[float]
    not_applicable: NotRequired[bool]
    automatic_fail: NotRequired[bool]
    applied_weight: NotRequired[float]
    earned_points: NotRequired[int]
    max_base_point: NotRequired[int]
    performance_category: NotRequired[PerformanceCategoryOrStr]

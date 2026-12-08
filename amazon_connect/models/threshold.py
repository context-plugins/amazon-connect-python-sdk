from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_threshold import ComparisonThresholdOrStr


class Threshold(SdkBaseModel):
    comparison: Optional[ComparisonThresholdOrStr] = Field(default=UNSET, alias="Comparison")
    """The type of comparison. Only "less than" (LT) comparisons are supported."""

    threshold_value: Optional[float] = Field(default=UNSET, alias="ThresholdValue")
    """The threshold value to compare."""


class ThresholdDict(TypedDict):
    comparison: NotRequired[ComparisonThresholdOrStr]
    threshold_value: NotRequired[float]

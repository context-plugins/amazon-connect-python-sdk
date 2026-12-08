from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThresholdV2(SdkBaseModel):
    comparison: Optional[str] = Field(default=UNSET, alias="Comparison")
    """The type of comparison. Currently, "less than" (LT), "less than equal" (LTE), and "greater than" (GT) comparisons
    are supported."""

    threshold_value: Optional[float] = Field(default=UNSET, alias="ThresholdValue")
    """The threshold value to compare."""


class ThresholdV2Dict(TypedDict):
    comparison: NotRequired[str]
    threshold_value: NotRequired[float]

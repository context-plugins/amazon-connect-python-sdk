from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.comparison import ComparisonOrStr


class MetricFilterNumberCondition(SdkBaseModel):
    comparison: ComparisonOrStr = Field(alias="Comparison")
    """The comparison operator. Valid values: LESSER (less than) | LESSER_OR_EQUAL (less than or equal to) | GREATER
    (greater than) | GREATER_OR_EQUAL (greater than or equal to)."""

    values: list[float] = Field(alias="Values")
    """The numeric values to compare against."""


class MetricFilterNumberConditionDict(TypedDict):
    comparison: ComparisonOrStr
    values: list[float]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_type_decimal_condition import ComparisonTypeDecimalConditionOrStr


class DecimalCondition(SdkBaseModel):
    field_name: Optional[str] = Field(default=UNSET, alias="FieldName")
    """A name of the decimal property to be searched."""

    min_value: Optional[float] = Field(default=UNSET, alias="MinValue")
    """A minimum value of the decimal property."""

    max_value: Optional[float] = Field(default=UNSET, alias="MaxValue")
    """A maximum value of the decimal property."""

    comparison_type: Optional[ComparisonTypeDecimalConditionOrStr] = Field(default=UNSET, alias="ComparisonType")
    """The type of comparison to be made when evaluating the decimal condition."""


class DecimalConditionDict(TypedDict):
    field_name: NotRequired[str]
    min_value: NotRequired[float]
    max_value: NotRequired[float]
    comparison_type: NotRequired[ComparisonTypeDecimalConditionOrStr]

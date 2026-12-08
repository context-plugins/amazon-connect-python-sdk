from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_type_number_condition import ComparisonTypeNumberConditionOrStr


class NumberCondition(SdkBaseModel):
    field_name: Optional[str] = Field(default=UNSET, alias="FieldName")
    """The name of the field in the number condition."""

    min_value: Optional[int] = Field(default=UNSET, alias="MinValue")
    """The minValue to be used while evaluating the number condition."""

    max_value: Optional[int] = Field(default=UNSET, alias="MaxValue")
    """The maxValue to be used while evaluating the number condition."""

    comparison_type: Optional[ComparisonTypeNumberConditionOrStr] = Field(default=UNSET, alias="ComparisonType")
    """The type of comparison to be made when evaluating the number condition."""


class NumberConditionDict(TypedDict):
    field_name: NotRequired[str]
    min_value: NotRequired[int]
    max_value: NotRequired[int]
    comparison_type: NotRequired[ComparisonTypeNumberConditionOrStr]

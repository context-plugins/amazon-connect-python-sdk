from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_type_date_time_condition import ComparisonTypeDateTimeConditionOrStr


class DateTimeCondition(SdkBaseModel):
    field_name: Optional[str] = Field(default=UNSET, alias="FieldName")
    """A name of the datetime property to be searched"""

    min_value: Optional[str] = Field(default=UNSET, alias="MinValue")
    """A minimum value of the property."""

    max_value: Optional[str] = Field(default=UNSET, alias="MaxValue")
    """A maximum value of the property."""

    comparison_type: Optional[ComparisonTypeDateTimeConditionOrStr] = Field(default=UNSET, alias="ComparisonType")
    """Datetime property comparison type."""


class DateTimeConditionDict(TypedDict):
    field_name: NotRequired[str]
    min_value: NotRequired[str]
    max_value: NotRequired[str]
    comparison_type: NotRequired[ComparisonTypeDateTimeConditionOrStr]

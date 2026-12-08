from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_type_date_condition import ComparisonTypeDateConditionOrStr


class DateCondition(SdkBaseModel):
    field_name: Optional[str] = Field(default=UNSET, alias="FieldName")
    """An object to specify the hours of operation override date field."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """An object to specify the hours of operation override date value."""

    comparison_type: Optional[ComparisonTypeDateConditionOrStr] = Field(default=UNSET, alias="ComparisonType")
    """An object to specify the hours of operation override date condition comparisonType."""


class DateConditionDict(TypedDict):
    field_name: NotRequired[str]
    value: NotRequired[str]
    comparison_type: NotRequired[ComparisonTypeDateConditionOrStr]

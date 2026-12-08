from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_type import ComparisonTypeOrStr


class StringCondition(SdkBaseModel):
    field_name: Optional[str] = Field(default=UNSET, alias="FieldName")
    """The name of the field in the string condition."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of the string."""

    comparison_type: Optional[ComparisonTypeOrStr] = Field(default=UNSET, alias="ComparisonType")
    """The type of comparison to be made when evaluating the string condition."""


class StringConditionDict(TypedDict):
    field_name: NotRequired[str]
    value: NotRequired[str]
    comparison_type: NotRequired[ComparisonTypeOrStr]

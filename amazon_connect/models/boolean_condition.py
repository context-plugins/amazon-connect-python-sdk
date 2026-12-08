from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_type_boolean_condition import ComparisonTypeBooleanConditionOrStr


class BooleanCondition(SdkBaseModel):
    field_name: Optional[str] = Field(default=UNSET, alias="FieldName")
    """A name of the property to be searched."""

    comparison_type: Optional[ComparisonTypeBooleanConditionOrStr] = Field(default=UNSET, alias="ComparisonType")
    """Boolean property comparison type."""


class BooleanConditionDict(TypedDict):
    field_name: NotRequired[str]
    comparison_type: NotRequired[ComparisonTypeBooleanConditionOrStr]

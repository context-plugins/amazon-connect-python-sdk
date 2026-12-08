from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_filter_v2_string_condition import ComparisonFilterV2StringConditionOrStr


class FilterV2StringCondition(SdkBaseModel):
    comparison: Optional[ComparisonFilterV2StringConditionOrStr] = Field(default=UNSET, alias="Comparison")
    """The string condition."""


class FilterV2StringConditionDict(TypedDict):
    comparison: NotRequired[ComparisonFilterV2StringConditionOrStr]

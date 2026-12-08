from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cases_field_value import CasesFieldValue, CasesFieldValueDict


class FieldFilter(SdkBaseModel):
    """Exactly one member is set."""

    equal_to: Optional[CasesFieldValue] = Field(default=UNSET, alias="equalTo")
    contains: Optional[CasesFieldValue] = UNSET
    greater_than: Optional[CasesFieldValue] = Field(default=UNSET, alias="greaterThan")
    greater_than_or_equal_to: Optional[CasesFieldValue] = Field(default=UNSET, alias="greaterThanOrEqualTo")
    less_than: Optional[CasesFieldValue] = Field(default=UNSET, alias="lessThan")
    less_than_or_equal_to: Optional[CasesFieldValue] = Field(default=UNSET, alias="lessThanOrEqualTo")


class FieldFilterDict(TypedDict):
    equal_to: NotRequired[CasesFieldValueDict]
    contains: NotRequired[CasesFieldValueDict]
    greater_than: NotRequired[CasesFieldValueDict]
    greater_than_or_equal_to: NotRequired[CasesFieldValueDict]
    less_than: NotRequired[CasesFieldValueDict]
    less_than_or_equal_to: NotRequired[CasesFieldValueDict]

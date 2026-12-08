from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cases_field_value import CasesFieldValue, CasesFieldValueDict
from .user_union import UserUnion, UserUnionDict


class DomainsCasesRequestUpdateCase(SdkBaseModel):
    fields: list[CasesFieldValue]
    """An array of objects with fieldId (matching ListFields/DescribeField) and value union data, structured identical
    to CreateCase."""

    performed_by: Optional[UserUnion] = Field(default=UNSET, alias="performedBy")
    """Exactly one member is set."""


class DomainsCasesRequestUpdateCaseDict(TypedDict):
    fields: list[CasesFieldValueDict]
    performed_by: NotRequired[UserUnionDict]

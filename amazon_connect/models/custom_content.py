from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cases_field_value import CasesFieldValue, CasesFieldValueDict


class CustomContent(SdkBaseModel):
    fields: list[CasesFieldValue]
    """List of field values for the Custom related item."""


class CustomContentDict(TypedDict):
    fields: list[CasesFieldValueDict]

from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cases_field_value import CasesFieldValue, CasesFieldValueDict


class CustomUpdateContent(SdkBaseModel):
    fields: list[CasesFieldValue]
    """List of updated field values for the Custom related item. All existing and new fields, and their associated
    values should be included. Fields not included as part of this request will be removed."""


class CustomUpdateContentDict(TypedDict):
    fields: list[CasesFieldValueDict]

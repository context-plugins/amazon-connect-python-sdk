from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CasesSort(SdkBaseModel):
    field_id: str = Field(alias="fieldId")
    """Unique identifier of a field."""

    sort_order: str = Field(alias="sortOrder")
    """Whether results should be sorted in ascending or descending order."""


class CasesSortDict(TypedDict):
    field_id: str
    sort_order: str

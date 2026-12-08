from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cases_field_value import CasesFieldValue, CasesFieldValueDict


class SearchCasesResponseItem(SdkBaseModel):
    case_id: str = Field(alias="caseId")
    """A unique identifier of the case."""

    template_id: str = Field(alias="templateId")
    """A unique identifier of a template."""

    fields: list[CasesFieldValue]
    """List of case field values."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that represent tags on a resource. Tags are used to organize, track, or control access
    for this resource."""


class SearchCasesResponseItemDict(TypedDict):
    case_id: str
    template_id: str
    fields: list[CasesFieldValueDict]
    tags: NotRequired[dict[str, str]]

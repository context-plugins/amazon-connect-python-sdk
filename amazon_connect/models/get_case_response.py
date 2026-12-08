from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cases_field_value import CasesFieldValue, CasesFieldValueDict


class GetCaseResponse(SdkBaseModel):
    fields: list[CasesFieldValue]
    """A list of detailed field information."""

    template_id: str = Field(alias="templateId")
    """A unique identifier of a template."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. This is null if there are no more results to return."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that represent tags on a resource. Tags are used to organize, track, or control access
    for this resource."""


class GetCaseResponseDict(TypedDict):
    fields: list[CasesFieldValueDict]
    template_id: str
    next_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]

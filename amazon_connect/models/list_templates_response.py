from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .template_summary import TemplateSummary, TemplateSummaryDict


class ListTemplatesResponse(SdkBaseModel):
    templates: list[TemplateSummary]
    """List of template summary objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. This is null if there are no more results to return."""


class ListTemplatesResponseDict(TypedDict):
    templates: list[TemplateSummaryDict]
    next_token: NotRequired[str]

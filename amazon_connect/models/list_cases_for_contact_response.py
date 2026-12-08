from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .case_summary import CaseSummary, CaseSummaryDict


class ListCasesForContactResponse(SdkBaseModel):
    cases: list[CaseSummary]
    """A list of Case summary information."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. This is null if there are no more results to return."""


class ListCasesForContactResponseDict(TypedDict):
    cases: list[CaseSummaryDict]
    next_token: NotRequired[str]

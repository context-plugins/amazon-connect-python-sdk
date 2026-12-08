from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_summary import EvaluationSummary, EvaluationSummaryDict


class ListContactEvaluationsResponse(SdkBaseModel):
    evaluation_summary_list: list[EvaluationSummary] = Field(alias="EvaluationSummaryList")
    """Provides details about a list of contact evaluations belonging to an instance."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results. This is always returned as null
    in the response."""


class ListContactEvaluationsResponseDict(TypedDict):
    evaluation_summary_list: list[EvaluationSummaryDict]
    next_token: NotRequired[str]

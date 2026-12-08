from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_search_summary import EvaluationSearchSummary, EvaluationSearchSummaryDict


class SearchContactEvaluationsResponse(SdkBaseModel):
    evaluation_search_summary_list: Optional[list[EvaluationSearchSummary]] = Field(
        default=UNSET, alias="EvaluationSearchSummaryList"
    )
    """Contains information about contact evaluations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total number of contact evaluations that matched your search query."""


class SearchContactEvaluationsResponseDict(TypedDict):
    evaluation_search_summary_list: NotRequired[list[EvaluationSearchSummaryDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]

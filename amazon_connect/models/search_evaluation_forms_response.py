from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_form_search_summary import EvaluationFormSearchSummary, EvaluationFormSearchSummaryDict


class SearchEvaluationFormsResponse(SdkBaseModel):
    evaluation_form_search_summary_list: Optional[list[EvaluationFormSearchSummary]] = Field(
        default=UNSET, alias="EvaluationFormSearchSummaryList"
    )
    """Information about the returned evaluation forms."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total number of evaluation forms that matched your search query."""


class SearchEvaluationFormsResponseDict(TypedDict):
    evaluation_form_search_summary_list: NotRequired[list[EvaluationFormSearchSummaryDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]

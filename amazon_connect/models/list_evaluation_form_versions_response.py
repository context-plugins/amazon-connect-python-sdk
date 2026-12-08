from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_form_version_summary import EvaluationFormVersionSummary, EvaluationFormVersionSummaryDict


class ListEvaluationFormVersionsResponse(SdkBaseModel):
    evaluation_form_version_summary_list: list[EvaluationFormVersionSummary] = Field(
        alias="EvaluationFormVersionSummaryList"
    )
    """Provides details about a list of evaluation forms belonging to an instance."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListEvaluationFormVersionsResponseDict(TypedDict):
    evaluation_form_version_summary_list: list[EvaluationFormVersionSummaryDict]
    next_token: NotRequired[str]

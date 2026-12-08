from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_form_summary import EvaluationFormSummary, EvaluationFormSummaryDict


class ListEvaluationFormsResponse(SdkBaseModel):
    evaluation_form_summary_list: list[EvaluationFormSummary] = Field(alias="EvaluationFormSummaryList")
    """Provides details about a list of evaluation forms belonging to an instance."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListEvaluationFormsResponseDict(TypedDict):
    evaluation_form_summary_list: list[EvaluationFormSummaryDict]
    next_token: NotRequired[str]

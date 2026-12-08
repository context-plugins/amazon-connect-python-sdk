from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_form_ai_version_summary import EvaluationFormAiVersionSummary, EvaluationFormAiVersionSummaryDict


class ListEvaluationFormAiVersionsResponse(SdkBaseModel):
    ai_version_summaries: list[EvaluationFormAiVersionSummary] = Field(alias="AIVersionSummaries")
    """The list of AI version summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListEvaluationFormAiVersionsResponseDict(TypedDict):
    ai_version_summaries: list[EvaluationFormAiVersionSummaryDict]
    next_token: NotRequired[str]

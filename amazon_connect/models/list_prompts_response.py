from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prompt_summary import PromptSummary, PromptSummaryDict


class ListPromptsResponse(SdkBaseModel):
    prompt_summary_list: Optional[list[PromptSummary]] = Field(default=UNSET, alias="PromptSummaryList")
    """Information about the prompts."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListPromptsResponseDict(TypedDict):
    prompt_summary_list: NotRequired[list[PromptSummaryDict]]
    next_token: NotRequired[str]

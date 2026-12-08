from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prompt import Prompt, PromptDict


class SearchPromptsResponse(SdkBaseModel):
    prompts: Optional[list[Prompt]] = Field(default=UNSET, alias="Prompts")
    """Information about the prompts."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total number of quick connects which matched your search query."""


class SearchPromptsResponseDict(TypedDict):
    prompts: NotRequired[list[PromptDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]

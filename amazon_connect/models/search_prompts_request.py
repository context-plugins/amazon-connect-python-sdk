from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prompt_search_criteria import PromptSearchCriteria, PromptSearchCriteriaDict
from .prompt_search_filter import PromptSearchFilter, PromptSearchFilterDict


class SearchPromptsRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""

    search_filter: Optional[PromptSearchFilter] = Field(default=UNSET, alias="SearchFilter")
    search_criteria: Optional[PromptSearchCriteria] = Field(default=UNSET, alias="SearchCriteria")


class SearchPromptsRequestDict(TypedDict):
    instance_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    search_filter: NotRequired[PromptSearchFilterDict]
    search_criteria: NotRequired[PromptSearchCriteriaDict]

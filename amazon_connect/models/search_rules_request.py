from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rules_search_criteria import RulesSearchCriteria, RulesSearchCriteriaDict
from .rules_search_filter import RulesSearchFilter, RulesSearchFilterDict


class SearchRulesRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    search_criteria: Optional[RulesSearchCriteria] = Field(default=UNSET, alias="SearchCriteria")
    search_filter: Optional[RulesSearchFilter] = Field(default=UNSET, alias="SearchFilter")


class SearchRulesRequestDict(TypedDict):
    instance_id: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    search_criteria: NotRequired[RulesSearchCriteriaDict]
    search_filter: NotRequired[RulesSearchFilterDict]

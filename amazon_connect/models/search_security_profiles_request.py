from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_profile_search_criteria import SecurityProfileSearchCriteria, SecurityProfileSearchCriteriaDict
from .security_profiles_search_filter import SecurityProfilesSearchFilter, SecurityProfilesSearchFilterDict


class SearchSecurityProfilesRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""

    search_criteria: Optional[SecurityProfileSearchCriteria] = Field(default=UNSET, alias="SearchCriteria")
    search_filter: Optional[SecurityProfilesSearchFilter] = Field(default=UNSET, alias="SearchFilter")


class SearchSecurityProfilesRequestDict(TypedDict):
    instance_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    search_criteria: NotRequired[SecurityProfileSearchCriteriaDict]
    search_filter: NotRequired[SecurityProfilesSearchFilterDict]

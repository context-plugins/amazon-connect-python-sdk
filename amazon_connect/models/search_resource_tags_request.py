from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_tags_search_criteria import ResourceTagsSearchCriteria, ResourceTagsSearchCriteriaDict


class SearchResourceTagsRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instanceId in the Amazon Resource Name (ARN) of
    the instance."""

    resource_types: Optional[list[str]] = Field(default=UNSET, alias="ResourceTypes")
    """The list of resource types to be used to search tags from. If not provided or if any empty list is provided, this
    API will search from all supported resource types. Note that lowercase and - are required. Supported resource types
    agent agent-state routing-profile standard-queue security-profile operating-hours prompt contact-flow flow- module
    transfer-destination (also known as quick connect) metric"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""

    search_criteria: Optional[ResourceTagsSearchCriteria] = Field(default=UNSET, alias="SearchCriteria")


class SearchResourceTagsRequestDict(TypedDict):
    instance_id: str
    resource_types: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    search_criteria: NotRequired[ResourceTagsSearchCriteriaDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_address_search_criteria import EmailAddressSearchCriteria, EmailAddressSearchCriteriaDict
from .email_address_search_filter import EmailAddressSearchFilter, EmailAddressSearchFilterDict


class SearchEmailAddressesRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    search_criteria: Optional[EmailAddressSearchCriteria] = Field(default=UNSET, alias="SearchCriteria")
    search_filter: Optional[EmailAddressSearchFilter] = Field(default=UNSET, alias="SearchFilter")


class SearchEmailAddressesRequestDict(TypedDict):
    instance_id: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    search_criteria: NotRequired[EmailAddressSearchCriteriaDict]
    search_filter: NotRequired[EmailAddressSearchFilterDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notification_search_criteria import NotificationSearchCriteria, NotificationSearchCriteriaDict
from .notification_search_filter import NotificationSearchFilter, NotificationSearchFilterDict


class SearchNotificationsRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon Resource Name (ARN) of
    the instance."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response to retrieve the next page
    of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page. Valid range is 1-100."""

    search_filter: Optional[NotificationSearchFilter] = Field(default=UNSET, alias="SearchFilter")
    search_criteria: Optional[NotificationSearchCriteria] = Field(default=UNSET, alias="SearchCriteria")


class SearchNotificationsRequestDict(TypedDict):
    instance_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    search_filter: NotRequired[NotificationSearchFilterDict]
    search_criteria: NotRequired[NotificationSearchCriteriaDict]

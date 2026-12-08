from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_data_filters import UserDataFilters, UserDataFiltersDict


class MetricsUserdataRequest(SdkBaseModel):
    filters: UserDataFilters = Field(alias="Filters")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""


class MetricsUserdataRequestDict(TypedDict):
    filters: UserDataFiltersDict
    next_token: NotRequired[str]
    max_results: NotRequired[int]

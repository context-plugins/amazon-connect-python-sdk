from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analytics_data_sets_result import AnalyticsDataSetsResult, AnalyticsDataSetsResultDict


class ListAnalyticsDataLakeDataSetsResponse(SdkBaseModel):
    results: Optional[list[AnalyticsDataSetsResult]] = Field(default=UNSET, alias="Results")
    """An array of successful results: DataSetId, DataSetName. This is a paginated API, so nextToken is given if there
    are more results to be returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListAnalyticsDataLakeDataSetsResponseDict(TypedDict):
    results: NotRequired[list[AnalyticsDataSetsResultDict]]
    next_token: NotRequired[str]

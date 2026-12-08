from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommender_filter_summary import RecommenderFilterSummary, RecommenderFilterSummaryDict


class ListRecommenderFiltersResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to retrieve the next page of results. Null if there are no more results to retrieve."""

    recommender_filters: Optional[list[RecommenderFilterSummary]] = Field(default=UNSET, alias="RecommenderFilters")
    """A list of recommender filters and their properties in the specified domain."""


class ListRecommenderFiltersResponseDict(TypedDict):
    next_token: NotRequired[str]
    recommender_filters: NotRequired[list[RecommenderFilterSummaryDict]]

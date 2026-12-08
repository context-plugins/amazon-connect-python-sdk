from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommender_summary import RecommenderSummary, RecommenderSummaryDict


class ListRecommendersResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to retrieve the next page of results. Null if there are no more results to retrieve."""

    recommenders: Optional[list[RecommenderSummary]] = Field(default=UNSET, alias="Recommenders")
    """A list of recommenders and their properties in the specified domain."""


class ListRecommendersResponseDict(TypedDict):
    next_token: NotRequired[str]
    recommenders: NotRequired[list[RecommenderSummaryDict]]

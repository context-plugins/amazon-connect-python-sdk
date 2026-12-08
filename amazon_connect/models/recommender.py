from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommender_filter import RecommenderFilter, RecommenderFilterDict
from .recommender_promotional_filter import RecommenderPromotionalFilter, RecommenderPromotionalFilterDict


class Recommender(SdkBaseModel):
    name: str = Field(alias="Name")
    """The unique name of the recommender."""

    filters: Optional[list[RecommenderFilter]] = Field(default=UNSET, alias="Filters")
    """A list of filters to apply to the returned recommendations. Filters define criteria for including or excluding
    items from the recommendation results."""

    promotional_filters: Optional[list[RecommenderPromotionalFilter]] = Field(default=UNSET, alias="PromotionalFilters")
    """A list of promotional filters to apply to the recommendations. Promotional filters allow you to promote specific
    items within a configurable subset of recommendation results."""


class RecommenderDict(TypedDict):
    name: str
    filters: NotRequired[list[RecommenderFilterDict]]
    promotional_filters: NotRequired[list[RecommenderPromotionalFilterDict]]

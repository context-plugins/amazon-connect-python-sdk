from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metadata_config import MetadataConfig, MetadataConfigDict
from .recommendation_diversity_config import RecommendationDiversityConfig, RecommendationDiversityConfigDict
from .recommender_filter import RecommenderFilter, RecommenderFilterDict
from .recommender_promotional_filter import RecommenderPromotionalFilter, RecommenderPromotionalFilterDict


class DomainsProfilesRecommendationsRequest(SdkBaseModel):
    recommender_name: str = Field(alias="RecommenderName")
    """The unique name of the recommender."""

    context: Optional[dict[str, str]] = Field(default=UNSET, alias="Context")
    """The contextual metadata used to provide dynamic runtime information to tailor recommendations."""

    recommender_filters: Optional[list[RecommenderFilter]] = Field(default=UNSET, alias="RecommenderFilters")
    """A list of filters to apply to the returned recommendations. Filters define criteria for including or excluding
    items from the recommendation results."""

    recommender_promotional_filters: Optional[list[RecommenderPromotionalFilter]] = Field(
        default=UNSET, alias="RecommenderPromotionalFilters"
    )
    """A list of promotional filters to apply to the recommendations. Promotional filters allow you to promote specific
    items within a configurable subset of recommendation results."""

    candidate_ids: Optional[list[str]] = Field(default=UNSET, alias="CandidateIds")
    """A list of item IDs to rank for the user. Use this when you want to re-rank a specific set of items rather than
    getting recommendations from the full item catalog. Required for personalized-ranking use cases."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of recommendations to return. The default value is 10."""

    metadata_config: Optional[MetadataConfig] = Field(default=UNSET, alias="MetadataConfig")
    diversity_config: Optional[RecommendationDiversityConfig] = Field(default=UNSET, alias="DiversityConfig")


class DomainsProfilesRecommendationsRequestDict(TypedDict):
    recommender_name: str
    context: NotRequired[dict[str, str]]
    recommender_filters: NotRequired[list[RecommenderFilterDict]]
    recommender_promotional_filters: NotRequired[list[RecommenderPromotionalFilterDict]]
    candidate_ids: NotRequired[list[str]]
    max_results: NotRequired[int]
    metadata_config: NotRequired[MetadataConfigDict]
    diversity_config: NotRequired[RecommendationDiversityConfigDict]

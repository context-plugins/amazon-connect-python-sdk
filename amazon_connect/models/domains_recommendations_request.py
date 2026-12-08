from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommendation_diversity_config import RecommendationDiversityConfig, RecommendationDiversityConfigDict
from .recommendation_metadata import RecommendationMetadata, RecommendationMetadataDict
from .recommender import Recommender, RecommenderDict


class DomainsRecommendationsRequest(SdkBaseModel):
    key_name: str = Field(alias="KeyName")
    """A searchable identifier of a customer profile. You can use a predefined key, such as _profileId, _phone, or
    _email, or a custom-defined key."""

    key_values: list[str] = Field(alias="KeyValues")
    """A list of key values. Provide one value for each field of the search key."""

    recommender: Recommender = Field(alias="Recommender")
    candidate_ids: Optional[list[str]] = Field(default=UNSET, alias="CandidateIds")
    """A list of item IDs to rank for the user. Use this when you want to re-rank a specific set of items rather than
    getting recommendations from the full item catalog. Required for personalized-ranking use cases."""

    context: Optional[dict[str, str]] = Field(default=UNSET, alias="Context")
    """The contextual metadata used to provide dynamic runtime information to tailor recommendations."""

    diversity: Optional[RecommendationDiversityConfig] = Field(default=UNSET, alias="Diversity")
    metadata: Optional[RecommendationMetadata] = Field(default=UNSET, alias="Metadata")
    max_recommendations: Optional[int] = Field(default=UNSET, alias="MaxRecommendations")
    """The maximum number of recommendations to return. The default value is 5."""


class DomainsRecommendationsRequestDict(TypedDict):
    key_name: str
    key_values: list[str]
    recommender: RecommenderDict
    candidate_ids: NotRequired[list[str]]
    context: NotRequired[dict[str, str]]
    diversity: NotRequired[RecommendationDiversityConfigDict]
    metadata: NotRequired[RecommendationMetadataDict]
    max_recommendations: NotRequired[int]

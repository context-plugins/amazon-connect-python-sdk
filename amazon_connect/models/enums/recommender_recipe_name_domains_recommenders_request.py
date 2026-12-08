from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecommenderRecipeNameDomainsRecommendersRequest(str, Enum):
    """The name of the recommeder recipe."""

    RECOMMENDED_FOR_YOU = "recommended-for-you"
    SIMILAR_ITEMS = "similar-items"
    FREQUENTLY_PAIRED_ITEMS = "frequently-paired-items"
    POPULAR_ITEMS = "popular-items"
    TRENDING_NOW = "trending-now"
    PERSONALIZED_RANKING = "personalized-ranking"

    __str__ = str.__str__


RecommenderRecipeNameDomainsRecommendersRequestOrStr: TypeAlias = Annotated[
    RecommenderRecipeNameDomainsRecommendersRequest | str,
    open_enum_validator(RecommenderRecipeNameDomainsRecommendersRequest),
]

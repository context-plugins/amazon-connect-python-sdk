from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecipeName(str, Enum):
    """The name of the recipe used by this recommender."""

    RECOMMENDED_FOR_YOU = "recommended-for-you"
    SIMILAR_ITEMS = "similar-items"
    FREQUENTLY_PAIRED_ITEMS = "frequently-paired-items"
    POPULAR_ITEMS = "popular-items"
    TRENDING_NOW = "trending-now"
    PERSONALIZED_RANKING = "personalized-ranking"

    __str__ = str.__str__


RecipeNameOrStr: TypeAlias = Annotated[RecipeName | str, open_enum_validator(RecipeName)]

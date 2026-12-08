from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommender_recipe import RecommenderRecipe, RecommenderRecipeDict


class ListRecommenderRecipesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to retrieve the next page of results. Null if there are no more results to retrieve."""

    recommender_recipes: Optional[list[RecommenderRecipe]] = Field(default=UNSET, alias="RecommenderRecipes")
    """A list of available recommender recipes and their properties."""


class ListRecommenderRecipesResponseDict(TypedDict):
    next_token: NotRequired[str]
    recommender_recipes: NotRequired[list[RecommenderRecipeDict]]

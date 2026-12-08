from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.recommender_recipe_name_domains_recommenders_request import (
    RecommenderRecipeNameDomainsRecommendersRequestOrStr,
)
from .profile_recommender_config import ProfileRecommenderConfig, ProfileRecommenderConfigDict


class DomainsRecommendersRequest(SdkBaseModel):
    recommender_recipe_name: RecommenderRecipeNameDomainsRecommendersRequestOrStr = Field(alias="RecommenderRecipeName")
    """The name of the recommeder recipe."""

    recommender_config: Optional[ProfileRecommenderConfig] = Field(default=UNSET, alias="RecommenderConfig")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the domain object type."""

    recommender_schema_name: Optional[str] = Field(default=UNSET, alias="RecommenderSchemaName")
    """The name of the recommender schema to use for this recommender. If not specified, the default schema is used."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class DomainsRecommendersRequestDict(TypedDict):
    recommender_recipe_name: RecommenderRecipeNameDomainsRecommendersRequestOrStr
    recommender_config: NotRequired[ProfileRecommenderConfigDict]
    description: NotRequired[str]
    recommender_schema_name: NotRequired[str]
    tags: NotRequired[dict[str, str]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .profile_recommender_config import ProfileRecommenderConfig, ProfileRecommenderConfigDict


class DomainsRecommendersRequestUpdateRecommender(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The new description to assign to the recommender."""

    recommender_config: Optional[ProfileRecommenderConfig] = Field(default=UNSET, alias="RecommenderConfig")
    recommender_version_name: Optional[str] = Field(default=UNSET, alias="RecommenderVersionName")
    """The name of a specific recommender version to activate as part of this update (for example, to roll back to a
    previously trained version)."""


class DomainsRecommendersRequestUpdateRecommenderDict(TypedDict):
    description: NotRequired[str]
    recommender_config: NotRequired[ProfileRecommenderConfigDict]
    recommender_version_name: NotRequired[str]

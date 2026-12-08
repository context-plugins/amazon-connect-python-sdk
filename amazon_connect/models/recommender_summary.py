from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.recipe_name import RecipeNameOrStr
from .enums.status_recommender_summary import StatusRecommenderSummaryOrStr
from .profile_recommender_config import ProfileRecommenderConfig, ProfileRecommenderConfigDict
from .recommender_update import RecommenderUpdate, RecommenderUpdateDict


class RecommenderSummary(SdkBaseModel):
    recommender_name: Optional[str] = Field(default=UNSET, alias="RecommenderName")
    """The name of the recommender."""

    recipe_name: Optional[RecipeNameOrStr] = Field(default=UNSET, alias="RecipeName")
    """The name of the recipe used by this recommender."""

    recommender_schema_name: Optional[str] = Field(default=UNSET, alias="RecommenderSchemaName")
    """The name of the recommender schema associated with this recommender."""

    recommender_config: Optional[ProfileRecommenderConfig] = Field(default=UNSET, alias="RecommenderConfig")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when the recommender was created."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the recommender's purpose and characteristics."""

    status: Optional[StatusRecommenderSummaryOrStr] = Field(default=UNSET, alias="Status")
    """The current operational status of the recommender."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The timestamp of when the recommender was edited."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="FailureReason")
    """If the recommender is in a failed state, provides the reason for the failure."""

    latest_recommender_update: Optional[RecommenderUpdate] = Field(default=UNSET, alias="LatestRecommenderUpdate")


class RecommenderSummaryDict(TypedDict):
    recommender_name: NotRequired[str]
    recipe_name: NotRequired[RecipeNameOrStr]
    recommender_schema_name: NotRequired[str]
    recommender_config: NotRequired[ProfileRecommenderConfigDict]
    created_at: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    status: NotRequired[StatusRecommenderSummaryOrStr]
    last_updated_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
    failure_reason: NotRequired[str]
    latest_recommender_update: NotRequired[RecommenderUpdateDict]

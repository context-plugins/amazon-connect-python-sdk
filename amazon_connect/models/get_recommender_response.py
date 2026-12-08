from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.recommender_recipe_name import RecommenderRecipeNameOrStr
from .enums.status_amazon_connect_service_recommenders_api import StatusAmazonConnectServiceRecommendersApiOrStr
from .profile_recommender_config import ProfileRecommenderConfig, ProfileRecommenderConfigDict
from .recommender_update import RecommenderUpdate, RecommenderUpdateDict
from .training_metrics import TrainingMetrics, TrainingMetricsDict


class GetRecommenderResponse(SdkBaseModel):
    recommender_name: str = Field(alias="RecommenderName")
    """The name of the recommender."""

    recommender_recipe_name: RecommenderRecipeNameOrStr = Field(alias="RecommenderRecipeName")
    """The name of the recipe used by the recommender to generate recommendations."""

    recommender_schema_name: Optional[str] = Field(default=UNSET, alias="RecommenderSchemaName")
    """The name of the recommender schema associated with this recommender."""

    recommender_config: Optional[ProfileRecommenderConfig] = Field(default=UNSET, alias="RecommenderConfig")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A detailed description of the recommender providing information about its purpose and functionality."""

    status: Optional[StatusAmazonConnectServiceRecommendersApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the recommender, indicating whether it is active, creating, updating, or in another
    state."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The timestamp of when the recommender was edited."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp of when the recommender was created."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="FailureReason")
    """If the recommender fails, provides the reason for the failure."""

    latest_recommender_update: Optional[RecommenderUpdate] = Field(default=UNSET, alias="LatestRecommenderUpdate")
    active_recommender_version_name: Optional[str] = Field(default=UNSET, alias="ActiveRecommenderVersionName")
    """The name of the recommender version currently serving recommendations. Omitted when no active recommender version
    is set."""

    training_metrics: Optional[list[TrainingMetrics]] = Field(default=UNSET, alias="TrainingMetrics")
    """A set of metrics that provide information about the recommender's training performance and accuracy."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class GetRecommenderResponseDict(TypedDict):
    recommender_name: str
    recommender_recipe_name: RecommenderRecipeNameOrStr
    recommender_schema_name: NotRequired[str]
    recommender_config: NotRequired[ProfileRecommenderConfigDict]
    description: NotRequired[str]
    status: NotRequired[StatusAmazonConnectServiceRecommendersApiOrStr]
    last_updated_at: NotRequired[RFC3339DateTime]
    created_at: NotRequired[RFC3339DateTime]
    failure_reason: NotRequired[str]
    latest_recommender_update: NotRequired[RecommenderUpdateDict]
    active_recommender_version_name: NotRequired[str]
    training_metrics: NotRequired[list[TrainingMetricsDict]]
    tags: NotRequired[dict[str, str]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_recommender_update import StatusRecommenderUpdateOrStr
from .profile_recommender_config import ProfileRecommenderConfig, ProfileRecommenderConfigDict


class RecommenderUpdate(SdkBaseModel):
    recommender_config: Optional[ProfileRecommenderConfig] = Field(default=UNSET, alias="RecommenderConfig")
    status: Optional[StatusRecommenderUpdateOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the recommender update operation."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when this recommender update was initiated."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The timestamp of when the recommender was edited."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="FailureReason")
    """If the update operation failed, provides the reason for the failure."""

    recommender_version_name: Optional[str] = Field(default=UNSET, alias="RecommenderVersionName")
    """The name of the recommender version associated with this update operation."""


class RecommenderUpdateDict(TypedDict):
    recommender_config: NotRequired[ProfileRecommenderConfigDict]
    status: NotRequired[StatusRecommenderUpdateOrStr]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    failure_reason: NotRequired[str]
    recommender_version_name: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_connect_service_recommender_filters_api import (
    StatusAmazonConnectServiceRecommenderFiltersApiOrStr,
)


class GetRecommenderFilterResponse(SdkBaseModel):
    recommender_filter_name: str = Field(alias="RecommenderFilterName")
    """The name of the recommender filter."""

    recommender_filter_expression: str = Field(alias="RecommenderFilterExpression")
    """The filter expression that defines which items to include or exclude from recommendations."""

    recommender_schema_name: Optional[str] = Field(default=UNSET, alias="RecommenderSchemaName")
    """The name of the recommender schema associated with this recommender filter."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The timestamp of when the recommender filter was created."""

    status: StatusAmazonConnectServiceRecommenderFiltersApiOrStr = Field(alias="Status")
    """The status of the recommender filter."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the recommender filter."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="FailureReason")
    """If the recommender filter failed, provides the reason for the failure."""

    tags: dict[str, str] = Field(alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class GetRecommenderFilterResponseDict(TypedDict):
    recommender_filter_name: str
    recommender_filter_expression: str
    recommender_schema_name: NotRequired[str]
    created_at: RFC3339DateTime
    status: StatusAmazonConnectServiceRecommenderFiltersApiOrStr
    description: NotRequired[str]
    failure_reason: NotRequired[str]
    tags: dict[str, str]

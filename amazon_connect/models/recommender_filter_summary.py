from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_recommender_filter_summary import StatusRecommenderFilterSummaryOrStr


class RecommenderFilterSummary(SdkBaseModel):
    recommender_filter_name: Optional[str] = Field(default=UNSET, alias="RecommenderFilterName")
    """The name of the recommender filter."""

    recommender_schema_name: Optional[str] = Field(default=UNSET, alias="RecommenderSchemaName")
    """The name of the recommender schema associated with this recommender filter."""

    recommender_filter_expression: Optional[str] = Field(default=UNSET, alias="RecommenderFilterExpression")
    """The filter expression that defines which items to include or exclude from recommendations."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when the recommender filter was created."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the recommender filter's purpose and characteristics."""

    status: Optional[StatusRecommenderFilterSummaryOrStr] = Field(default=UNSET, alias="Status")
    """The current operational status of the recommender filter."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="FailureReason")
    """If the recommender filter is in a failed state, provides the reason for the failure."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class RecommenderFilterSummaryDict(TypedDict):
    recommender_filter_name: NotRequired[str]
    recommender_schema_name: NotRequired[str]
    recommender_filter_expression: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    status: NotRequired[StatusRecommenderFilterSummaryOrStr]
    failure_reason: NotRequired[str]
    tags: NotRequired[dict[str, str]]

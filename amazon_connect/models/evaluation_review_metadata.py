from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .evaluation_review_request_comment import EvaluationReviewRequestComment, EvaluationReviewRequestCommentDict


class EvaluationReviewMetadata(SdkBaseModel):
    review_id: Optional[str] = Field(default=UNSET, alias="ReviewId")
    """The unique identifier for the evaluation review."""

    requested_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RequestedTime")
    """The timestamp when the evaluation review was requested."""

    requested_by: Optional[str] = Field(default=UNSET, alias="RequestedBy")
    """The user who requested the evaluation review."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """The timestamp when the evaluation review was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The user who created the evaluation review."""

    review_request_comments: list[EvaluationReviewRequestComment] = Field(alias="ReviewRequestComments")
    """Comments provided when requesting the evaluation review."""


class EvaluationReviewMetadataDict(TypedDict):
    review_id: NotRequired[str]
    requested_time: NotRequired[RFC3339DateTime]
    requested_by: NotRequired[str]
    created_time: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    review_request_comments: list[EvaluationReviewRequestCommentDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class EvaluationReviewRequestComment(SdkBaseModel):
    comment: Optional[str] = Field(default=UNSET, alias="Comment")
    """The text content of the review request comment."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """The timestamp when the evaluation review request comment was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The user who created the evaluation review request comment."""


class EvaluationReviewRequestCommentDict(TypedDict):
    comment: NotRequired[str]
    created_time: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateRecommenderFilterResponse(SdkBaseModel):
    recommender_filter_arn: str = Field(alias="RecommenderFilterArn")
    """The Amazon Resource Name (ARN) of the recommender filter."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class CreateRecommenderFilterResponseDict(TypedDict):
    recommender_filter_arn: str
    tags: NotRequired[dict[str, str]]

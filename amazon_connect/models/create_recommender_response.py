from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateRecommenderResponse(SdkBaseModel):
    recommender_arn: str = Field(alias="RecommenderArn")
    """The ARN of the recommender"""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class CreateRecommenderResponseDict(TypedDict):
    recommender_arn: str
    tags: NotRequired[dict[str, str]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateRecommenderResponse(SdkBaseModel):
    recommender_name: str = Field(alias="RecommenderName")
    """The name of the recommender that was updated."""


class UpdateRecommenderResponseDict(TypedDict):
    recommender_name: str

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommender_config import RecommenderConfig, RecommenderConfigDict


class ContentAttributes(SdkBaseModel):
    recommender_config: Optional[RecommenderConfig] = Field(default=UNSET, alias="RecommenderConfig")


class ContentAttributesDict(TypedDict):
    recommender_config: NotRequired[RecommenderConfigDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .catalog_item import CatalogItem, CatalogItemDict


class Recommendation(SdkBaseModel):
    catalog_item: Optional[CatalogItem] = Field(default=UNSET, alias="CatalogItem")
    score: Optional[float] = Field(default=UNSET, alias="Score")
    """Recommendation Score between 0 and 1."""


class RecommendationDict(TypedDict):
    catalog_item: NotRequired[CatalogItemDict]
    score: NotRequired[float]

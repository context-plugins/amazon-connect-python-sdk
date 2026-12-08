from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecommendationDiversityConfig(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Whether diversity-aware recommendations are enabled for this request."""

    values: Optional[dict[str, int]] = Field(default=UNSET, alias="Values")
    """An optional map of placeholder name to integer cap value used to resolve $name placeholders defined in the
    recommender's DiversityConfig at inference time. Up to 2 entries are supported."""


class RecommendationDiversityConfigDict(TypedDict):
    enabled: bool
    values: NotRequired[dict[str, int]]

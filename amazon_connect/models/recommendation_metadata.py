from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecommendationMetadata(SdkBaseModel):
    columns: Optional[list[str]] = Field(default=UNSET, alias="Columns")
    """A list of metadata column names from your Items dataset to include in the recommendation response."""


class RecommendationMetadataDict(TypedDict):
    columns: NotRequired[list[str]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetadataConfig(SdkBaseModel):
    metadata_columns: Optional[list[str]] = Field(default=UNSET, alias="MetadataColumns")
    """A list of metadata column names from your Items dataset to include in the recommendation response."""


class MetadataConfigDict(TypedDict):
    metadata_columns: NotRequired[list[str]]

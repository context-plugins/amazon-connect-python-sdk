from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RelatedItemEventIncludedData(SdkBaseModel):
    include_content: bool = Field(alias="includeContent")
    """Details of what related item data is published through the case event stream."""


class RelatedItemEventIncludedDataDict(TypedDict):
    include_content: bool

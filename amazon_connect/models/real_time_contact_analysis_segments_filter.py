from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .categories_attribute_filter import CategoriesAttributeFilter, CategoriesAttributeFilterDict


class RealTimeContactAnalysisSegmentsFilter(SdkBaseModel):
    categories_attribute_filter: Optional[CategoriesAttributeFilter] = Field(
        default=UNSET, alias="CategoriesAttributeFilter"
    )


class RealTimeContactAnalysisSegmentsFilterDict(TypedDict):
    categories_attribute_filter: NotRequired[CategoriesAttributeFilterDict]

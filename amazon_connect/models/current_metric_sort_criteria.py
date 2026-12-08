from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.sort_by_metric import SortByMetricOrStr
from .enums.sort_order import SortOrderOrStr


class CurrentMetricSortCriteria(SdkBaseModel):
    sort_by_metric: Optional[SortByMetricOrStr] = Field(default=UNSET, alias="SortByMetric")
    sort_order: Optional[SortOrderOrStr] = Field(default=UNSET, alias="SortOrder")
    """The way to sort."""


class CurrentMetricSortCriteriaDict(TypedDict):
    sort_by_metric: NotRequired[SortByMetricOrStr]
    sort_order: NotRequired[SortOrderOrStr]

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .get_object_type_attribute_statistics_stats import (
    GetObjectTypeAttributeStatisticsStats,
    GetObjectTypeAttributeStatisticsStatsDict,
)


class GetObjectTypeAttributeStatisticsResponse(SdkBaseModel):
    statistics: GetObjectTypeAttributeStatisticsStats = Field(alias="Statistics")
    calculated_at: RFC3339DateTime = Field(alias="CalculatedAt")
    """Time when this statistics was calculated."""


class GetObjectTypeAttributeStatisticsResponseDict(TypedDict):
    statistics: GetObjectTypeAttributeStatisticsStatsDict
    calculated_at: RFC3339DateTime

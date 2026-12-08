from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .get_object_type_attribute_statistics_percentiles import (
    GetObjectTypeAttributeStatisticsPercentiles,
    GetObjectTypeAttributeStatisticsPercentilesDict,
)


class GetObjectTypeAttributeStatisticsStats(SdkBaseModel):
    maximum: float = Field(alias="Maximum")
    """The maximum value found in the attribute dataset."""

    minimum: float = Field(alias="Minimum")
    """The minimum value found in the attribute dataset."""

    average: float = Field(alias="Average")
    """The arithmetic mean of the attribute values."""

    standard_deviation: float = Field(alias="StandardDeviation")
    """The standard deviation of the attribute values, measuring their spread around the mean."""

    percentiles: GetObjectTypeAttributeStatisticsPercentiles = Field(alias="Percentiles")


class GetObjectTypeAttributeStatisticsStatsDict(TypedDict):
    maximum: float
    minimum: float
    average: float
    standard_deviation: float
    percentiles: GetObjectTypeAttributeStatisticsPercentilesDict

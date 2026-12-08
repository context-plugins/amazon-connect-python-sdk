from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetObjectTypeAttributeStatisticsPercentiles(SdkBaseModel):
    p5: float = Field(alias="P5")
    """The 5th percentile value of the attribute."""

    p25: float = Field(alias="P25")
    """The 25th percentile value of the attribute."""

    p50: float = Field(alias="P50")
    """The 50th percentile (median) value of the attribute."""

    p75: float = Field(alias="P75")
    """The 75th percentile value of the attribute."""

    p95: float = Field(alias="P95")
    """The 95th percentile value of the attribute."""


class GetObjectTypeAttributeStatisticsPercentilesDict(TypedDict):
    p5: float
    p25: float
    p50: float
    p75: float
    p95: float

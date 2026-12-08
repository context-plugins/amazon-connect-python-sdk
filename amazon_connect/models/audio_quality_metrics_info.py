from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AudioQualityMetricsInfo(SdkBaseModel):
    quality_score: Optional[float] = Field(default=UNSET, alias="QualityScore")
    """Number measuring the estimated quality of the media connection."""

    potential_quality_issues: Optional[list[str]] = Field(default=UNSET, alias="PotentialQualityIssues")
    """List of potential issues causing degradation of quality on a media connection. If the service did not detect any
    potential quality issues the list is empty. Valid values: HighPacketLoss | HighRoundTripTime | HighJitterBuffer"""


class AudioQualityMetricsInfoDict(TypedDict):
    quality_score: NotRequired[float]
    potential_quality_issues: NotRequired[list[str]]

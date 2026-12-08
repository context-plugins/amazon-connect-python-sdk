from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audio_quality_metrics_info import AudioQualityMetricsInfo, AudioQualityMetricsInfoDict


class CustomerQualityMetrics(SdkBaseModel):
    audio: Optional[AudioQualityMetricsInfo] = Field(default=UNSET, alias="Audio")


class CustomerQualityMetricsDict(TypedDict):
    audio: NotRequired[AudioQualityMetricsInfoDict]

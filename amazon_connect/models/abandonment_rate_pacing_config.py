from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AbandonmentRatePacingConfig(SdkBaseModel):
    target_rate: float = Field(alias="targetRate")
    connection_start_point: str = Field(alias="connectionStartPoint")
    """Event from which connectionThresholdSeconds is measured."""

    connection_threshold_seconds: int = Field(alias="connectionThresholdSeconds")
    """Seconds after connectionStartPoint before a contact counts as abandoned."""

    evaluation_window: str = Field(alias="evaluationWindow")
    """Rolling window over which abandonmentRate is computed."""


class AbandonmentRatePacingConfigDict(TypedDict):
    target_rate: float
    connection_start_point: str
    connection_threshold_seconds: int
    evaluation_window: str

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pacing_strategy import PacingStrategy, PacingStrategyDict


class PredictiveConfig(SdkBaseModel):
    bandwidth_allocation: float = Field(alias="bandwidthAllocation")
    pacing_strategies: Optional[list[PacingStrategy]] = Field(default=UNSET, alias="pacingStrategies")
    """Pacing strategies the dialer enforces simultaneously."""


class PredictiveConfigDict(TypedDict):
    bandwidth_allocation: float
    pacing_strategies: NotRequired[list[PacingStrategyDict]]

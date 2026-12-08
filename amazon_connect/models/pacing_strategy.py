from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .abandonment_rate_pacing_config import AbandonmentRatePacingConfig, AbandonmentRatePacingConfigDict


class PacingStrategy(SdkBaseModel):
    """Exactly one member is set."""

    abandonment_rate: Optional[AbandonmentRatePacingConfig] = Field(default=UNSET, alias="abandonmentRate")


class PacingStrategyDict(TypedDict):
    abandonment_rate: NotRequired[AbandonmentRatePacingConfigDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentless_dialer_config import AgentlessDialerConfig, AgentlessDialerConfigDict
from .predictive_dialer_config import PredictiveDialerConfig, PredictiveDialerConfigDict
from .progressive_dialer_config import ProgressiveDialerConfig, ProgressiveDialerConfigDict


class DialerConfig(SdkBaseModel):
    """Exactly one member is set."""

    progressive_dialer_config: Optional[ProgressiveDialerConfig] = Field(default=UNSET, alias="progressiveDialerConfig")
    predictive_dialer_config: Optional[PredictiveDialerConfig] = Field(default=UNSET, alias="predictiveDialerConfig")
    agentless_dialer_config: Optional[AgentlessDialerConfig] = Field(default=UNSET, alias="agentlessDialerConfig")


class DialerConfigDict(TypedDict):
    progressive_dialer_config: NotRequired[ProgressiveDialerConfigDict]
    predictive_dialer_config: NotRequired[PredictiveDialerConfigDict]
    agentless_dialer_config: NotRequired[AgentlessDialerConfigDict]

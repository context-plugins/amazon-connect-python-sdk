from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .outbound_strategy_config import OutboundStrategyConfig, OutboundStrategyConfigDict


class OutboundStrategy(SdkBaseModel):
    type_: Literal["AGENT_FIRST"] = Field(default="AGENT_FIRST", alias="Type")
    """Type of the outbound strategy."""

    config: Optional[OutboundStrategyConfig] = Field(default=UNSET, alias="Config")


class OutboundStrategyDict(TypedDict):
    type_: Literal["AGENT_FIRST"]
    config: NotRequired[OutboundStrategyConfigDict]

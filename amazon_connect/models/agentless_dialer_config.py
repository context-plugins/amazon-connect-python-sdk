from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AgentlessDialerConfig(SdkBaseModel):
    dialing_capacity: Optional[float] = Field(default=UNSET, alias="dialingCapacity")


class AgentlessDialerConfigDict(TypedDict):
    dialing_capacity: NotRequired[float]

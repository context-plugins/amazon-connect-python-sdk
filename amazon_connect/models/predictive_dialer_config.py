from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PredictiveDialerConfig(SdkBaseModel):
    bandwidth_allocation: float = Field(alias="bandwidthAllocation")
    dialing_capacity: Optional[float] = Field(default=UNSET, alias="dialingCapacity")


class PredictiveDialerConfigDict(TypedDict):
    bandwidth_allocation: float
    dialing_capacity: NotRequired[float]

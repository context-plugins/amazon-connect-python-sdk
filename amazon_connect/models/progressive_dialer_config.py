from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProgressiveDialerConfig(SdkBaseModel):
    bandwidth_allocation: float = Field(alias="bandwidthAllocation")
    dialing_capacity: Optional[float] = Field(default=UNSET, alias="dialingCapacity")


class ProgressiveDialerConfigDict(TypedDict):
    bandwidth_allocation: float
    dialing_capacity: NotRequired[float]

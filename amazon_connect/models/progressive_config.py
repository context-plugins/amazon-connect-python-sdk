from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProgressiveConfig(SdkBaseModel):
    bandwidth_allocation: float = Field(alias="bandwidthAllocation")


class ProgressiveConfigDict(TypedDict):
    bandwidth_allocation: float

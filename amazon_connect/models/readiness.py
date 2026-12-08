from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Readiness(SdkBaseModel):
    progress_percentage: Optional[int] = Field(default=UNSET, alias="ProgressPercentage")
    """Approximately how far the Calculated Attribute creation is from completion."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Any customer messaging."""


class ReadinessDict(TypedDict):
    progress_percentage: NotRequired[int]
    message: NotRequired[str]

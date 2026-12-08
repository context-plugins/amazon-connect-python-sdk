from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HoursOfOperationTimeSlice(SdkBaseModel):
    hours: int = Field(alias="Hours")
    """The hours."""

    minutes: int = Field(alias="Minutes")
    """The minutes."""


class HoursOfOperationTimeSliceDict(TypedDict):
    hours: int
    minutes: int

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValueRange(SdkBaseModel):
    start: int = Field(alias="Start")
    """The start time of when to include objects. Use positive numbers to indicate that the starting point is in the
    past, and negative numbers to indicate it is in the future."""

    end: int = Field(alias="End")
    """The end time of when to include objects. Use positive numbers to indicate that the starting point is in the past,
    and negative numbers to indicate it is in the future."""


class ValueRangeDict(TypedDict):
    start: int
    end: int

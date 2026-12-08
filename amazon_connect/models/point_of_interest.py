from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PointOfInterest(SdkBaseModel):
    begin_offset_millis: int = Field(alias="BeginOffsetMillis")
    """The beginning offset (in milliseconds) where the match was detected."""

    end_offset_millis: int = Field(alias="EndOffsetMillis")
    """The ending offset (in milliseconds) where the match was detected."""


class PointOfInterestDict(TypedDict):
    begin_offset_millis: int
    end_offset_millis: int

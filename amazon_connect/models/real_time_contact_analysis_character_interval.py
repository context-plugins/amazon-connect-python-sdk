from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RealTimeContactAnalysisCharacterInterval(SdkBaseModel):
    begin_offset_char: int = Field(alias="BeginOffsetChar")
    """The beginning of the character interval."""

    end_offset_char: int = Field(alias="EndOffsetChar")
    """The end of the character interval."""


class RealTimeContactAnalysisCharacterIntervalDict(TypedDict):
    begin_offset_char: int
    end_offset_char: int

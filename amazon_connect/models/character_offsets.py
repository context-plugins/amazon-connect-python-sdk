from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CharacterOffsets(SdkBaseModel):
    begin_offset_char: int = Field(alias="BeginOffsetChar")
    """The beginning of the issue."""

    end_offset_char: int = Field(alias="EndOffsetChar")
    """The end of the issue."""


class CharacterOffsetsDict(TypedDict):
    begin_offset_char: int
    end_offset_char: int

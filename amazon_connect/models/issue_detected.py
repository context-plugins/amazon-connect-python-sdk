from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .character_offsets import CharacterOffsets, CharacterOffsetsDict


class IssueDetected(SdkBaseModel):
    character_offsets: CharacterOffsets = Field(alias="CharacterOffsets")


class IssueDetectedDict(TypedDict):
    character_offsets: CharacterOffsetsDict

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transcript import Transcript, TranscriptDict


class ContactAnalysis(SdkBaseModel):
    transcript: Optional[Transcript] = Field(default=UNSET, alias="Transcript")


class ContactAnalysisDict(TypedDict):
    transcript: NotRequired[TranscriptDict]

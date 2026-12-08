from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .speaker import Speaker, SpeakerDict


class OptOutSpeakerResponse(SdkBaseModel):
    speaker: Optional[Speaker] = Field(default=UNSET, alias="Speaker")


class OptOutSpeakerResponseDict(TypedDict):
    speaker: NotRequired[SpeakerDict]

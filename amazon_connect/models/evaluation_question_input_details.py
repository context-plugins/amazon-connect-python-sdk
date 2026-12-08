from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.transcript_type import TranscriptTypeOrStr


class EvaluationQuestionInputDetails(SdkBaseModel):
    transcript_type: Optional[TranscriptTypeOrStr] = Field(default=UNSET, alias="TranscriptType")
    """Transcript type."""


class EvaluationQuestionInputDetailsDict(TypedDict):
    transcript_type: NotRequired[TranscriptTypeOrStr]

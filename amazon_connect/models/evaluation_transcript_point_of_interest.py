from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_suggested_answer_transcript_millisecond_offsets import (
    EvaluationSuggestedAnswerTranscriptMillisecondOffsets,
    EvaluationSuggestedAnswerTranscriptMillisecondOffsetsDict,
)


class EvaluationTranscriptPointOfInterest(SdkBaseModel):
    millisecond_offsets: Optional[EvaluationSuggestedAnswerTranscriptMillisecondOffsets] = Field(
        default=UNSET, alias="MillisecondOffsets"
    )
    transcript_segment: Optional[str] = Field(default=UNSET, alias="TranscriptSegment")
    """Segment of transcript."""


class EvaluationTranscriptPointOfInterestDict(TypedDict):
    millisecond_offsets: NotRequired[EvaluationSuggestedAnswerTranscriptMillisecondOffsetsDict]
    transcript_segment: NotRequired[str]

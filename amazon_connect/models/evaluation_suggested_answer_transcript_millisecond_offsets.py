from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EvaluationSuggestedAnswerTranscriptMillisecondOffsets(SdkBaseModel):
    begin_offset_millis: int = Field(alias="BeginOffsetMillis")
    """Offset in milliseconds from the beginning of the transcript."""


class EvaluationSuggestedAnswerTranscriptMillisecondOffsetsDict(TypedDict):
    begin_offset_millis: int

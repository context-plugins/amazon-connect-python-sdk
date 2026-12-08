from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_transcript_point_of_interest import (
    EvaluationTranscriptPointOfInterest,
    EvaluationTranscriptPointOfInterestDict,
)


class EvaluationGenAiAnswerAnalysisDetails(SdkBaseModel):
    justification: Optional[str] = Field(default=UNSET, alias="Justification")
    """Generative AI automation answer justification."""

    points_of_interest: Optional[list[EvaluationTranscriptPointOfInterest]] = Field(
        default=UNSET, alias="PointsOfInterest"
    )
    """Generative AI automation answer analysis points of interest."""


class EvaluationGenAiAnswerAnalysisDetailsDict(TypedDict):
    justification: NotRequired[str]
    points_of_interest: NotRequired[list[EvaluationTranscriptPointOfInterestDict]]

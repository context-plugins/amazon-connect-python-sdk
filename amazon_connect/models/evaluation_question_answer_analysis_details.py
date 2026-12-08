from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_contact_lens_answer_analysis_details import (
    EvaluationContactLensAnswerAnalysisDetails,
    EvaluationContactLensAnswerAnalysisDetailsDict,
)
from .evaluation_gen_ai_answer_analysis_details import (
    EvaluationGenAiAnswerAnalysisDetails,
    EvaluationGenAiAnswerAnalysisDetailsDict,
)


class EvaluationQuestionAnswerAnalysisDetails(SdkBaseModel):
    """Exactly one member is set."""

    gen_ai: Optional[EvaluationGenAiAnswerAnalysisDetails] = Field(default=UNSET, alias="GenAI")
    contact_lens: Optional[EvaluationContactLensAnswerAnalysisDetails] = Field(default=UNSET, alias="ContactLens")


class EvaluationQuestionAnswerAnalysisDetailsDict(TypedDict):
    gen_ai: NotRequired[EvaluationGenAiAnswerAnalysisDetailsDict]
    contact_lens: NotRequired[EvaluationContactLensAnswerAnalysisDetailsDict]

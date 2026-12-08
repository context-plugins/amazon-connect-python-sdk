from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.analysis_type import AnalysisTypeOrStr
from .enums.status_amazon_connect_service_contact_evaluations_api import (
    StatusAmazonConnectServiceContactEvaluationsApiOrStr,
)
from .evaluation_answer_data import EvaluationAnswerData, EvaluationAnswerDataDict
from .evaluation_question_answer_analysis_details import (
    EvaluationQuestionAnswerAnalysisDetails,
    EvaluationQuestionAnswerAnalysisDetailsDict,
)
from .evaluation_question_input_details import EvaluationQuestionInputDetails, EvaluationQuestionInputDetailsDict


class EvaluationSuggestedAnswer(SdkBaseModel):
    value: Optional[EvaluationAnswerData] = Field(default=UNSET, alias="Value")
    """Exactly one member is set."""

    status: StatusAmazonConnectServiceContactEvaluationsApiOrStr = Field(alias="Status")
    """The status of the suggested answer. D"""

    input: Optional[EvaluationQuestionInputDetails] = Field(default=UNSET, alias="Input")
    analysis_type: AnalysisTypeOrStr = Field(alias="AnalysisType")
    """Type of analysis used to provide suggested answer."""

    analysis_details: Optional[EvaluationQuestionAnswerAnalysisDetails] = Field(default=UNSET, alias="AnalysisDetails")
    """Exactly one member is set."""


class EvaluationSuggestedAnswerDict(TypedDict):
    value: NotRequired[EvaluationAnswerDataDict]
    status: StatusAmazonConnectServiceContactEvaluationsApiOrStr
    input: NotRequired[EvaluationQuestionInputDetailsDict]
    analysis_type: AnalysisTypeOrStr
    analysis_details: NotRequired[EvaluationQuestionAnswerAnalysisDetailsDict]

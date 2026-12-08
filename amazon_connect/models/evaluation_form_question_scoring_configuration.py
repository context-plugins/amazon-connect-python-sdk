from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_form_score_threshold import EvaluationFormScoreThreshold, EvaluationFormScoreThresholdDict
from .question_points_configuration import QuestionPointsConfiguration, QuestionPointsConfigurationDict


class EvaluationFormQuestionScoringConfiguration(SdkBaseModel):
    points_configuration: Optional[QuestionPointsConfiguration] = Field(default=UNSET, alias="PointsConfiguration")
    is_excluded_from_scoring: Optional[bool] = Field(default=UNSET, alias="IsExcludedFromScoring")
    """The flag to exclude the question from scoring."""

    score_thresholds: Optional[list[EvaluationFormScoreThreshold]] = Field(default=UNSET, alias="ScoreThresholds")
    """The score thresholds for performance categories."""


class EvaluationFormQuestionScoringConfigurationDict(TypedDict):
    points_configuration: NotRequired[QuestionPointsConfigurationDict]
    is_excluded_from_scoring: NotRequired[bool]
    score_thresholds: NotRequired[list[EvaluationFormScoreThresholdDict]]

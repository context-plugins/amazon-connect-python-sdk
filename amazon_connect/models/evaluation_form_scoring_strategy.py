from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode import ModeOrStr
from .enums.status_evaluation_form_scoring_strategy import StatusEvaluationFormScoringStrategyOrStr
from .evaluation_form_score_threshold import EvaluationFormScoreThreshold, EvaluationFormScoreThresholdDict


class EvaluationFormScoringStrategy(SdkBaseModel):
    mode: ModeOrStr = Field(alias="Mode")
    """The scoring mode of the evaluation form."""

    status: StatusEvaluationFormScoringStrategyOrStr = Field(alias="Status")
    """The scoring status of the evaluation form."""

    score_thresholds: Optional[list[EvaluationFormScoreThreshold]] = Field(default=UNSET, alias="ScoreThresholds")
    """The score thresholds for performance categories."""


class EvaluationFormScoringStrategyDict(TypedDict):
    mode: ModeOrStr
    status: StatusEvaluationFormScoringStrategyOrStr
    score_thresholds: NotRequired[list[EvaluationFormScoreThresholdDict]]

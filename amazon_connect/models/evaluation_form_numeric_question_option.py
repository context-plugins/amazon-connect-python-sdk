from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automatic_fail_configuration import AutomaticFailConfiguration, AutomaticFailConfigurationDict
from .question_option_points_configuration import (
    QuestionOptionPointsConfiguration,
    QuestionOptionPointsConfigurationDict,
)


class EvaluationFormNumericQuestionOption(SdkBaseModel):
    min_value: int = Field(alias="MinValue")
    """The minimum answer value of the range option."""

    max_value: int = Field(alias="MaxValue")
    """The maximum answer value of the range option."""

    score: Optional[int] = Field(default=UNSET, alias="Score")
    """The score assigned to answer values within the range option."""

    automatic_fail: Optional[bool] = Field(default=UNSET, alias="AutomaticFail")
    """The flag to mark the option as automatic fail. If an automatic fail answer is provided, the overall evaluation
    gets a score of 0."""

    automatic_fail_configuration: Optional[AutomaticFailConfiguration] = Field(
        default=UNSET, alias="AutomaticFailConfiguration"
    )
    points_configuration: Optional[QuestionOptionPointsConfiguration] = Field(
        default=UNSET, alias="PointsConfiguration"
    )


class EvaluationFormNumericQuestionOptionDict(TypedDict):
    min_value: int
    max_value: int
    score: NotRequired[int]
    automatic_fail: NotRequired[bool]
    automatic_fail_configuration: NotRequired[AutomaticFailConfigurationDict]
    points_configuration: NotRequired[QuestionOptionPointsConfigurationDict]

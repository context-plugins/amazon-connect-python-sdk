from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.question_type import QuestionTypeOrStr
from .evaluation_form_item_enablement_configuration import (
    EvaluationFormItemEnablementConfiguration,
    EvaluationFormItemEnablementConfigurationDict,
)
from .evaluation_form_metric_configuration import (
    EvaluationFormMetricConfiguration,
    EvaluationFormMetricConfigurationDict,
)
from .evaluation_form_question_scoring_configuration import (
    EvaluationFormQuestionScoringConfiguration,
    EvaluationFormQuestionScoringConfigurationDict,
)
from .evaluation_form_question_type_properties import (
    EvaluationFormQuestionTypeProperties,
    EvaluationFormQuestionTypePropertiesDict,
)


class EvaluationFormQuestion(SdkBaseModel):
    title: str = Field(alias="Title")
    """The title of the question."""

    instructions: Optional[str] = Field(default=UNSET, alias="Instructions")
    """The instructions of the section."""

    ref_id: str = Field(alias="RefId")
    """The identifier of the question. An identifier must be unique within the evaluation form."""

    not_applicable_enabled: Optional[bool] = Field(default=UNSET, alias="NotApplicableEnabled")
    """The flag to enable not applicable answers to the question."""

    question_type: QuestionTypeOrStr = Field(alias="QuestionType")
    """The type of the question."""

    question_type_properties: Optional[EvaluationFormQuestionTypeProperties] = Field(
        default=UNSET, alias="QuestionTypeProperties"
    )
    """Exactly one member is set."""

    enablement: Optional[EvaluationFormItemEnablementConfiguration] = Field(default=UNSET, alias="Enablement")
    weight: Optional[float] = Field(default=UNSET, alias="Weight")
    """The scoring weight of the section."""

    scoring_configuration: Optional[EvaluationFormQuestionScoringConfiguration] = Field(
        default=UNSET, alias="ScoringConfiguration"
    )
    metric_configuration: Optional[EvaluationFormMetricConfiguration] = Field(
        default=UNSET, alias="MetricConfiguration"
    )


class EvaluationFormQuestionDict(TypedDict):
    title: str
    instructions: NotRequired[str]
    ref_id: str
    not_applicable_enabled: NotRequired[bool]
    question_type: QuestionTypeOrStr
    question_type_properties: NotRequired[EvaluationFormQuestionTypePropertiesDict]
    enablement: NotRequired[EvaluationFormItemEnablementConfigurationDict]
    weight: NotRequired[float]
    scoring_configuration: NotRequired[EvaluationFormQuestionScoringConfigurationDict]
    metric_configuration: NotRequired[EvaluationFormMetricConfigurationDict]

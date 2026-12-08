from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_form_auto_evaluation_configuration import (
    EvaluationFormAutoEvaluationConfiguration,
    EvaluationFormAutoEvaluationConfigurationDict,
)
from .evaluation_form_item import EvaluationFormItem, EvaluationFormItemDict
from .evaluation_form_language_configuration import (
    EvaluationFormLanguageConfiguration,
    EvaluationFormLanguageConfigurationDict,
)
from .evaluation_form_scoring_strategy import EvaluationFormScoringStrategy, EvaluationFormScoringStrategyDict
from .evaluation_form_target_configuration import (
    EvaluationFormTargetConfiguration,
    EvaluationFormTargetConfigurationDict,
)
from .evaluation_review_configuration import EvaluationReviewConfiguration, EvaluationReviewConfigurationDict


class EvaluationFormContent(SdkBaseModel):
    evaluation_form_version: int = Field(alias="EvaluationFormVersion")
    """A version of the evaluation form."""

    evaluation_form_id: str = Field(alias="EvaluationFormId")
    """The unique identifier for the evaluation form."""

    evaluation_form_arn: str = Field(alias="EvaluationFormArn")
    """The Amazon Resource Name (ARN) for the evaluation form resource."""

    title: str = Field(alias="Title")
    """A title of the evaluation form."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the evaluation form."""

    items: list[EvaluationFormItem] = Field(alias="Items")
    """Items that are part of the evaluation form. The total number of sections and questions must not exceed 100 each.
    Questions must be contained in a section."""

    scoring_strategy: Optional[EvaluationFormScoringStrategy] = Field(default=UNSET, alias="ScoringStrategy")
    auto_evaluation_configuration: Optional[EvaluationFormAutoEvaluationConfiguration] = Field(
        default=UNSET, alias="AutoEvaluationConfiguration"
    )
    target_configuration: Optional[EvaluationFormTargetConfiguration] = Field(
        default=UNSET, alias="TargetConfiguration"
    )
    language_configuration: Optional[EvaluationFormLanguageConfiguration] = Field(
        default=UNSET, alias="LanguageConfiguration"
    )
    review_configuration: Optional[EvaluationReviewConfiguration] = Field(default=UNSET, alias="ReviewConfiguration")
    ai_version: Optional[str] = Field(default=UNSET, alias="AIVersion")
    """The AI version to use for the evaluation form. This specifies which AI model version is used for automated
    evaluations."""


class EvaluationFormContentDict(TypedDict):
    evaluation_form_version: int
    evaluation_form_id: str
    evaluation_form_arn: str
    title: str
    description: NotRequired[str]
    items: list[EvaluationFormItemDict]
    scoring_strategy: NotRequired[EvaluationFormScoringStrategyDict]
    auto_evaluation_configuration: NotRequired[EvaluationFormAutoEvaluationConfigurationDict]
    target_configuration: NotRequired[EvaluationFormTargetConfigurationDict]
    language_configuration: NotRequired[EvaluationFormLanguageConfigurationDict]
    review_configuration: NotRequired[EvaluationReviewConfigurationDict]
    ai_version: NotRequired[str]

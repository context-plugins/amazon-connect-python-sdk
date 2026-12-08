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


class EvaluationFormsRequest(SdkBaseModel):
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
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    as_draft: Optional[bool] = Field(default=UNSET, alias="AsDraft")
    """A boolean flag indicating whether to create evaluation form in draft state."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    review_configuration: Optional[EvaluationReviewConfiguration] = Field(default=UNSET, alias="ReviewConfiguration")
    target_configuration: Optional[EvaluationFormTargetConfiguration] = Field(
        default=UNSET, alias="TargetConfiguration"
    )
    language_configuration: Optional[EvaluationFormLanguageConfiguration] = Field(
        default=UNSET, alias="LanguageConfiguration"
    )
    ai_version: Optional[str] = Field(default=UNSET, alias="AIVersion")
    """The AI version to use for the evaluation form. This specifies which AI model version is used for automated
    evaluations."""


class EvaluationFormsRequestDict(TypedDict):
    title: str
    description: NotRequired[str]
    items: list[EvaluationFormItemDict]
    scoring_strategy: NotRequired[EvaluationFormScoringStrategyDict]
    auto_evaluation_configuration: NotRequired[EvaluationFormAutoEvaluationConfigurationDict]
    client_token: NotRequired[str]
    as_draft: NotRequired[bool]
    tags: NotRequired[dict[str, str]]
    review_configuration: NotRequired[EvaluationReviewConfigurationDict]
    target_configuration: NotRequired[EvaluationFormTargetConfigurationDict]
    language_configuration: NotRequired[EvaluationFormLanguageConfigurationDict]
    ai_version: NotRequired[str]

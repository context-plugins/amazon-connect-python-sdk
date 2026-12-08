from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.latest_validation_status import LatestValidationStatusOrStr
from .enums.status_amazon_connect_service_evaluation_forms_api import StatusAmazonConnectServiceEvaluationFormsApiOrStr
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


class EvaluationForm(SdkBaseModel):
    evaluation_form_id: str = Field(alias="EvaluationFormId")
    """The unique identifier for the evaluation form."""

    evaluation_form_version: int = Field(alias="EvaluationFormVersion")
    """A version of the evaluation form."""

    locked: bool = Field(alias="Locked")
    """The flag indicating whether the evaluation form is locked for changes."""

    evaluation_form_arn: str = Field(alias="EvaluationFormArn")
    """The Amazon Resource Name (ARN) for the evaluation form resource."""

    title: str = Field(alias="Title")
    """A title of the evaluation form."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the evaluation form."""

    status: StatusAmazonConnectServiceEvaluationFormsApiOrStr = Field(alias="Status")
    """The status of the evaluation form."""

    items: list[EvaluationFormItem] = Field(alias="Items")
    """Items that are part of the evaluation form. The total number of sections and questions must not exceed 100 each.
    Questions must be contained in a section."""

    scoring_strategy: Optional[EvaluationFormScoringStrategy] = Field(default=UNSET, alias="ScoringStrategy")
    created_time: RFC3339DateTime = Field(alias="CreatedTime")
    """The timestamp for when the evaluation form was created."""

    created_by: str = Field(alias="CreatedBy")
    """The Amazon Resource Name (ARN) of the user who created the evaluation form."""

    last_modified_time: RFC3339DateTime = Field(alias="LastModifiedTime")
    """The timestamp for when the evaluation form was last updated."""

    last_modified_by: str = Field(alias="LastModifiedBy")
    """The Amazon Resource Name (ARN) of the user who last updated the evaluation form."""

    auto_evaluation_configuration: Optional[EvaluationFormAutoEvaluationConfiguration] = Field(
        default=UNSET, alias="AutoEvaluationConfiguration"
    )
    review_configuration: Optional[EvaluationReviewConfiguration] = Field(default=UNSET, alias="ReviewConfiguration")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    target_configuration: Optional[EvaluationFormTargetConfiguration] = Field(
        default=UNSET, alias="TargetConfiguration"
    )
    language_configuration: Optional[EvaluationFormLanguageConfiguration] = Field(
        default=UNSET, alias="LanguageConfiguration"
    )
    latest_validation_status: Optional[LatestValidationStatusOrStr] = Field(
        default=UNSET, alias="LatestValidationStatus"
    )
    """The status of the most recent validation run for this evaluation form. Valid values: IN_PROGRESS, COMPLETED,
    FAILED."""

    last_validation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastValidationTime")
    """The timestamp when the most recent validation was started for this evaluation form."""

    ai_version: Optional[str] = Field(default=UNSET, alias="AIVersion")
    """The AI version to use for the evaluation form. This specifies which AI model version is used for automated
    evaluations."""


class EvaluationFormDict(TypedDict):
    evaluation_form_id: str
    evaluation_form_version: int
    locked: bool
    evaluation_form_arn: str
    title: str
    description: NotRequired[str]
    status: StatusAmazonConnectServiceEvaluationFormsApiOrStr
    items: list[EvaluationFormItemDict]
    scoring_strategy: NotRequired[EvaluationFormScoringStrategyDict]
    created_time: RFC3339DateTime
    created_by: str
    last_modified_time: RFC3339DateTime
    last_modified_by: str
    auto_evaluation_configuration: NotRequired[EvaluationFormAutoEvaluationConfigurationDict]
    review_configuration: NotRequired[EvaluationReviewConfigurationDict]
    tags: NotRequired[dict[str, str]]
    target_configuration: NotRequired[EvaluationFormTargetConfigurationDict]
    language_configuration: NotRequired[EvaluationFormLanguageConfigurationDict]
    latest_validation_status: NotRequired[LatestValidationStatusOrStr]
    last_validation_time: NotRequired[RFC3339DateTime]
    ai_version: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.contact_interaction_type import ContactInteractionTypeOrStr
from .enums.evaluation_form_language import EvaluationFormLanguageOrStr
from .enums.status_evaluation_form_search_summary import StatusEvaluationFormSearchSummaryOrStr


class EvaluationFormSearchSummary(SdkBaseModel):
    evaluation_form_id: str = Field(alias="EvaluationFormId")
    """The unique identifier for the evaluation form."""

    evaluation_form_arn: str = Field(alias="EvaluationFormArn")
    """The Amazon Resource Name (ARN) for the evaluation form resource."""

    title: str = Field(alias="Title")
    """The title of the evaluation form."""

    status: StatusEvaluationFormSearchSummaryOrStr = Field(alias="Status")
    """The status of the evaluation form."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the evaluation form."""

    created_time: RFC3339DateTime = Field(alias="CreatedTime")
    """When the evaluation form was created."""

    created_by: str = Field(alias="CreatedBy")
    """Who created the evaluation form."""

    last_modified_time: RFC3339DateTime = Field(alias="LastModifiedTime")
    """When the evaluation form was last changed."""

    last_modified_by: str = Field(alias="LastModifiedBy")
    """Who changed the evaluation form."""

    last_activated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastActivatedTime")
    """When the evaluation format was last activated."""

    last_activated_by: Optional[str] = Field(default=UNSET, alias="LastActivatedBy")
    """The ID of user who last activated evaluation form."""

    latest_version: int = Field(alias="LatestVersion")
    """Latest version of the evaluation form."""

    active_version: Optional[int] = Field(default=UNSET, alias="ActiveVersion")
    """Active version of the evaluation form."""

    auto_evaluation_enabled: Optional[bool] = Field(default=UNSET, alias="AutoEvaluationEnabled")
    """Whether automated evaluation is enabled."""

    evaluation_form_language: Optional[EvaluationFormLanguageOrStr] = Field(
        default=UNSET, alias="EvaluationFormLanguage"
    )
    """The language of the evaluation form."""

    contact_interaction_type: Optional[ContactInteractionTypeOrStr] = Field(
        default=UNSET, alias="ContactInteractionType"
    )
    """The contact interaction type for this evaluation form."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    ai_version: Optional[str] = Field(default=UNSET, alias="AIVersion")
    """The AI version to use for the evaluation form. This specifies which AI model version is used for automated
    evaluations."""


class EvaluationFormSearchSummaryDict(TypedDict):
    evaluation_form_id: str
    evaluation_form_arn: str
    title: str
    status: StatusEvaluationFormSearchSummaryOrStr
    description: NotRequired[str]
    created_time: RFC3339DateTime
    created_by: str
    last_modified_time: RFC3339DateTime
    last_modified_by: str
    last_activated_time: NotRequired[RFC3339DateTime]
    last_activated_by: NotRequired[str]
    latest_version: int
    active_version: NotRequired[int]
    auto_evaluation_enabled: NotRequired[bool]
    evaluation_form_language: NotRequired[EvaluationFormLanguageOrStr]
    contact_interaction_type: NotRequired[ContactInteractionTypeOrStr]
    tags: NotRequired[dict[str, str]]
    ai_version: NotRequired[str]

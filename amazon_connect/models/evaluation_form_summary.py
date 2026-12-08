from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class EvaluationFormSummary(SdkBaseModel):
    evaluation_form_id: str = Field(alias="EvaluationFormId")
    """The unique identifier for the evaluation form."""

    evaluation_form_arn: str = Field(alias="EvaluationFormArn")
    """The Amazon Resource Name (ARN) for the evaluation form resource."""

    title: str = Field(alias="Title")
    """A title of the evaluation form."""

    created_time: RFC3339DateTime = Field(alias="CreatedTime")
    """The timestamp for when the evaluation form was created."""

    created_by: str = Field(alias="CreatedBy")
    """The Amazon Resource Name (ARN) of the user who created the evaluation form."""

    last_modified_time: RFC3339DateTime = Field(alias="LastModifiedTime")
    """The timestamp for when the evaluation form was last updated."""

    last_modified_by: str = Field(alias="LastModifiedBy")
    """The Amazon Resource Name (ARN) of the user who last updated the evaluation form."""

    last_activated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastActivatedTime")
    """The timestamp for when the evaluation form was last activated."""

    last_activated_by: Optional[str] = Field(default=UNSET, alias="LastActivatedBy")
    """The Amazon Resource Name (ARN) of the user who last activated the evaluation form."""

    latest_version: int = Field(alias="LatestVersion")
    """The version number of the latest evaluation form version."""

    active_version: Optional[int] = Field(default=UNSET, alias="ActiveVersion")
    """The version of the active evaluation form version."""


class EvaluationFormSummaryDict(TypedDict):
    evaluation_form_id: str
    evaluation_form_arn: str
    title: str
    created_time: RFC3339DateTime
    created_by: str
    last_modified_time: RFC3339DateTime
    last_modified_by: str
    last_activated_time: NotRequired[RFC3339DateTime]
    last_activated_by: NotRequired[str]
    latest_version: int
    active_version: NotRequired[int]

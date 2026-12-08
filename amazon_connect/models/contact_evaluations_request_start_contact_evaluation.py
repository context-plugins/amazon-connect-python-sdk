from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_evaluation_configuration import AutoEvaluationConfiguration, AutoEvaluationConfigurationDict


class ContactEvaluationsRequestStartContactEvaluation(SdkBaseModel):
    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact in this instance of Connect Customer."""

    evaluation_form_id: str = Field(alias="EvaluationFormId")
    """The unique identifier for the evaluation form."""

    auto_evaluation_configuration: Optional[AutoEvaluationConfiguration] = Field(
        default=UNSET, alias="AutoEvaluationConfiguration"
    )
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class ContactEvaluationsRequestStartContactEvaluationDict(TypedDict):
    contact_id: str
    evaluation_form_id: str
    auto_evaluation_configuration: NotRequired[AutoEvaluationConfigurationDict]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]

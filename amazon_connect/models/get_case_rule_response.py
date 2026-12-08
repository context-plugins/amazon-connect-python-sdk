from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .case_rule_details import CaseRuleDetails, CaseRuleDetailsDict


class GetCaseRuleResponse(SdkBaseModel):
    case_rule_id: str = Field(alias="caseRuleId")
    """Unique identifier of a case rule."""

    name: str
    """Name of the case rule."""

    case_rule_arn: str = Field(alias="caseRuleArn")
    """The Amazon Resource Name (ARN) of the case rule."""

    rule: CaseRuleDetails
    """Exactly one member is set."""

    description: Optional[str] = UNSET
    """Description of a case rule."""

    deleted: Optional[bool] = UNSET
    """Indicates whether the resource has been deleted."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdTime")
    """Timestamp when the resource was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")
    """Timestamp when the resource was created or last modified."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that represent tags on a resource. Tags are used to organize, track, or control access
    for this resource."""


class GetCaseRuleResponseDict(TypedDict):
    case_rule_id: str
    name: str
    case_rule_arn: str
    rule: CaseRuleDetailsDict
    description: NotRequired[str]
    deleted: NotRequired[bool]
    created_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]

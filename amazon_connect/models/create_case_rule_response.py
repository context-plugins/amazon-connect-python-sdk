from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateCaseRuleResponse(SdkBaseModel):
    case_rule_id: str = Field(alias="caseRuleId")
    """Unique identifier of a case rule."""

    case_rule_arn: str = Field(alias="caseRuleArn")
    """The Amazon Resource Name (ARN) of a case rule."""


class CreateCaseRuleResponseDict(TypedDict):
    case_rule_id: str
    case_rule_arn: str

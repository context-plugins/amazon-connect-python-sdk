from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CaseRuleSummary(SdkBaseModel):
    case_rule_id: str = Field(alias="caseRuleId")
    """Unique identifier of a case rule."""

    name: str
    """Name of the case rule."""

    case_rule_arn: str = Field(alias="caseRuleArn")
    """The Amazon Resource Name (ARN) of the case rule."""

    rule_type: str = Field(alias="ruleType")
    """Possible types for a rule."""

    description: Optional[str] = UNSET
    """Description of a case rule."""


class CaseRuleSummaryDict(TypedDict):
    case_rule_id: str
    name: str
    case_rule_arn: str
    rule_type: str
    description: NotRequired[str]

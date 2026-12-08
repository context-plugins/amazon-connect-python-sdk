from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .case_rule_details import CaseRuleDetails, CaseRuleDetailsDict


class DomainsCaseRulesRequestUpdateCaseRule(SdkBaseModel):
    name: Optional[str] = UNSET
    """Name of the case rule."""

    description: Optional[str] = UNSET
    """Description of a case rule."""

    rule: Optional[CaseRuleDetails] = UNSET
    """Exactly one member is set."""


class DomainsCaseRulesRequestUpdateCaseRuleDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    rule: NotRequired[CaseRuleDetailsDict]

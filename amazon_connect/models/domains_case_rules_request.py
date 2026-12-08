from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .case_rule_details import CaseRuleDetails, CaseRuleDetailsDict


class DomainsCaseRulesRequest(SdkBaseModel):
    name: str
    """Name of the case rule."""

    description: Optional[str] = UNSET
    """The description of a case rule."""

    rule: CaseRuleDetails
    """Exactly one member is set."""


class DomainsCaseRulesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    rule: CaseRuleDetailsDict

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .case_rule_identifier import CaseRuleIdentifier, CaseRuleIdentifierDict


class DomainsRulesBatchRequest(SdkBaseModel):
    case_rules: list[CaseRuleIdentifier] = Field(alias="caseRules")
    """A list of case rule identifiers."""


class DomainsRulesBatchRequestDict(TypedDict):
    case_rules: list[CaseRuleIdentifierDict]

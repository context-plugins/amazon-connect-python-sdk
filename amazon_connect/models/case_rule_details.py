from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_options_case_rule import FieldOptionsCaseRule, FieldOptionsCaseRuleDict
from .hidden_case_rule import HiddenCaseRule, HiddenCaseRuleDict
from .required_case_rule import RequiredCaseRule, RequiredCaseRuleDict


class CaseRuleDetails(SdkBaseModel):
    """Exactly one member is set."""

    required: Optional[RequiredCaseRule] = UNSET
    field_options: Optional[FieldOptionsCaseRule] = Field(default=UNSET, alias="fieldOptions")
    hidden: Optional[HiddenCaseRule] = UNSET


class CaseRuleDetailsDict(TypedDict):
    required: NotRequired[RequiredCaseRuleDict]
    field_options: NotRequired[FieldOptionsCaseRuleDict]
    hidden: NotRequired[HiddenCaseRuleDict]

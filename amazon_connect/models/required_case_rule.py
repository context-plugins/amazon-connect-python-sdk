from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cases_boolean_condition import CasesBooleanCondition, CasesBooleanConditionDict


class RequiredCaseRule(SdkBaseModel):
    default_value: bool = Field(alias="defaultValue")
    """The value of the rule (that is, whether the field is required) should none of the conditions evaluate to true."""

    conditions: list[CasesBooleanCondition]
    """List of conditions for the required rule; the first condition to evaluate to true dictates the value of the
    rule."""


class RequiredCaseRuleDict(TypedDict):
    default_value: bool
    conditions: list[CasesBooleanConditionDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cases_boolean_condition import CasesBooleanCondition, CasesBooleanConditionDict


class HiddenCaseRule(SdkBaseModel):
    default_value: bool = Field(alias="defaultValue")
    """Whether the field is hidden when no conditions match."""

    conditions: list[CasesBooleanCondition]
    """A list of conditions that determine field visibility."""


class HiddenCaseRuleDict(TypedDict):
    default_value: bool
    conditions: list[CasesBooleanConditionDict]

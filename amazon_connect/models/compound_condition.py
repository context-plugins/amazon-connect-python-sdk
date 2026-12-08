from __future__ import annotations

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from ..core import SdkBaseModel

if TYPE_CHECKING:
    from .cases_boolean_condition import CasesBooleanCondition, CasesBooleanConditionDict


class CompoundCondition(SdkBaseModel):
    conditions: list[CasesBooleanCondition]
    """The list of conditions to combine using the logical operator. For API users: A case rule can have a maximum of 5
    conditions, spread across a maximum of 2 levels of nesting."""


class CompoundConditionDict(TypedDict):
    conditions: list[CasesBooleanConditionDict]

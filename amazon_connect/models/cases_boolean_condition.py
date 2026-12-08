from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .boolean_operands import BooleanOperands, BooleanOperandsDict
from .compound_condition import CompoundCondition, CompoundConditionDict


class CasesBooleanCondition(SdkBaseModel):
    """Exactly one member is set."""

    equal_to: Optional[BooleanOperands] = Field(default=UNSET, alias="equalTo")
    not_equal_to: Optional[BooleanOperands] = Field(default=UNSET, alias="notEqualTo")
    and_all: Optional[CompoundCondition] = Field(default=UNSET, alias="andAll")
    or_all: Optional[CompoundCondition] = Field(default=UNSET, alias="orAll")


class CasesBooleanConditionDict(TypedDict):
    equal_to: NotRequired[BooleanOperandsDict]
    not_equal_to: NotRequired[BooleanOperandsDict]
    and_all: NotRequired[CompoundConditionDict]
    or_all: NotRequired[CompoundConditionDict]

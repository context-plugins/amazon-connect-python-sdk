from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule_attribute_and_condition import RuleAttributeAndCondition, RuleAttributeAndConditionDict
from .tag_condition import TagCondition, TagConditionDict


class RuleAttributeFilter(SdkBaseModel):
    or_conditions: Optional[list[RuleAttributeAndCondition]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions which would be applied together with an OR condition."""

    and_condition: Optional[RuleAttributeAndCondition] = Field(default=UNSET, alias="AndCondition")
    tag_condition: Optional[TagCondition] = Field(default=UNSET, alias="TagCondition")


class RuleAttributeFilterDict(TypedDict):
    or_conditions: NotRequired[list[RuleAttributeAndConditionDict]]
    and_condition: NotRequired[RuleAttributeAndConditionDict]
    tag_condition: NotRequired[TagConditionDict]

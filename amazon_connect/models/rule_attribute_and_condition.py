from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_condition import TagCondition, TagConditionDict


class RuleAttributeAndCondition(SdkBaseModel):
    tag_conditions: Optional[list[TagCondition]] = Field(default=UNSET, alias="TagConditions")
    """A list of tag conditions that need to be applied with AND condition."""


class RuleAttributeAndConditionDict(TypedDict):
    tag_conditions: NotRequired[list[TagConditionDict]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_condition import TagCondition, TagConditionDict


class CategoriesAttributeAndCondition(SdkBaseModel):
    tag_conditions: Optional[list[TagCondition]] = Field(default=UNSET, alias="TagConditions")
    """A list of tag conditions. All of the tag conditions must be met for the condition to match."""


class CategoriesAttributeAndConditionDict(TypedDict):
    tag_conditions: NotRequired[list[TagConditionDict]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .categories_attribute_and_condition import CategoriesAttributeAndCondition, CategoriesAttributeAndConditionDict
from .tag_condition import TagCondition, TagConditionDict


class CategoriesAttributeFilter(SdkBaseModel):
    or_conditions: Optional[list[CategoriesAttributeAndCondition]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions that the filter evaluates using OR logic. A category segment matches when at least one of
    the conditions in the list is met."""

    and_condition: Optional[CategoriesAttributeAndCondition] = Field(default=UNSET, alias="AndCondition")
    tag_condition: Optional[TagCondition] = Field(default=UNSET, alias="TagCondition")


class CategoriesAttributeFilterDict(TypedDict):
    or_conditions: NotRequired[list[CategoriesAttributeAndConditionDict]]
    and_condition: NotRequired[CategoriesAttributeAndConditionDict]
    tag_condition: NotRequired[TagConditionDict]

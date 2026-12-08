from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_evaluation_attribute_condition import (
    ContactEvaluationAttributeCondition,
    ContactEvaluationAttributeConditionDict,
)
from .tag_condition import TagCondition, TagConditionDict


class ContactEvaluationAttributeAndCondition(SdkBaseModel):
    tag_conditions: Optional[list[TagCondition]] = Field(default=UNSET, alias="TagConditions")
    """A list of tag conditions to apply."""

    attribute_conditions: Optional[list[ContactEvaluationAttributeCondition]] = Field(
        default=UNSET, alias="AttributeConditions"
    )
    """A list of attribute conditions to apply."""


class ContactEvaluationAttributeAndConditionDict(TypedDict):
    tag_conditions: NotRequired[list[TagConditionDict]]
    attribute_conditions: NotRequired[list[ContactEvaluationAttributeConditionDict]]

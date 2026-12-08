from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_evaluation_attribute_and_condition import (
    ContactEvaluationAttributeAndCondition,
    ContactEvaluationAttributeAndConditionDict,
)
from .contact_evaluation_attribute_condition import (
    ContactEvaluationAttributeCondition,
    ContactEvaluationAttributeConditionDict,
)
from .tag_condition import TagCondition, TagConditionDict


class ContactEvaluationAttributeFilter(SdkBaseModel):
    or_conditions: Optional[list[ContactEvaluationAttributeAndCondition]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions which would be applied together with an OR condition."""

    and_condition: Optional[ContactEvaluationAttributeAndCondition] = Field(default=UNSET, alias="AndCondition")
    tag_condition: Optional[TagCondition] = Field(default=UNSET, alias="TagCondition")
    contact_evaluation_attribute_condition: Optional[ContactEvaluationAttributeCondition] = Field(
        default=UNSET, alias="ContactEvaluationAttributeCondition"
    )


class ContactEvaluationAttributeFilterDict(TypedDict):
    or_conditions: NotRequired[list[ContactEvaluationAttributeAndConditionDict]]
    and_condition: NotRequired[ContactEvaluationAttributeAndConditionDict]
    tag_condition: NotRequired[TagConditionDict]
    contact_evaluation_attribute_condition: NotRequired[ContactEvaluationAttributeConditionDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_evaluation_attribute_value import ContactEvaluationAttributeValue, ContactEvaluationAttributeValueDict
from .enums.attribute_key import AttributeKeyOrStr
from .enums.comparison_type_contact_evaluation_attribute_condition import (
    ComparisonTypeContactEvaluationAttributeConditionOrStr,
)


class ContactEvaluationAttributeCondition(SdkBaseModel):
    attribute_key: Optional[AttributeKeyOrStr] = Field(default=UNSET, alias="AttributeKey")
    """The key of the attribute."""

    attribute_value: Optional[ContactEvaluationAttributeValue] = Field(default=UNSET, alias="AttributeValue")
    comparison_type: Optional[ComparisonTypeContactEvaluationAttributeConditionOrStr] = Field(
        default=UNSET, alias="ComparisonType"
    )
    """The comparison type for the condition."""


class ContactEvaluationAttributeConditionDict(TypedDict):
    attribute_key: NotRequired[AttributeKeyOrStr]
    attribute_value: NotRequired[ContactEvaluationAttributeValueDict]
    comparison_type: NotRequired[ComparisonTypeContactEvaluationAttributeConditionOrStr]

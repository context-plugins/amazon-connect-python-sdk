from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_condition import AttributeCondition, AttributeConditionDict


class Expression(SdkBaseModel):
    attribute_condition: Optional[AttributeCondition] = Field(default=UNSET, alias="AttributeCondition")
    and_expression: Optional[list[Expression]] = Field(default=UNSET, alias="AndExpression")
    """List of routing expressions which will be AND-ed together."""

    or_expression: Optional[list[Expression]] = Field(default=UNSET, alias="OrExpression")
    """List of routing expressions which will be OR-ed together."""

    not_attribute_condition: Optional[AttributeCondition] = Field(default=UNSET, alias="NotAttributeCondition")


class ExpressionDict(TypedDict):
    attribute_condition: NotRequired[AttributeConditionDict]
    and_expression: NotRequired[list[ExpressionDict]]
    or_expression: NotRequired[list[ExpressionDict]]
    not_attribute_condition: NotRequired[AttributeConditionDict]

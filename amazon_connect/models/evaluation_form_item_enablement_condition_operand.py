from __future__ import annotations

from typing import TYPE_CHECKING

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_form_item_enablement_expression import (
    EvaluationFormItemEnablementExpression,
    EvaluationFormItemEnablementExpressionDict,
)

if TYPE_CHECKING:
    from .evaluation_form_item_enablement_condition import (
        EvaluationFormItemEnablementCondition,
        EvaluationFormItemEnablementConditionDict,
    )


class EvaluationFormItemEnablementConditionOperand(SdkBaseModel):
    """Exactly one member is set."""

    expression: Optional[EvaluationFormItemEnablementExpression] = Field(default=UNSET, alias="Expression")
    condition: Optional[EvaluationFormItemEnablementCondition] = Field(default=UNSET, alias="Condition")


class EvaluationFormItemEnablementConditionOperandDict(TypedDict):
    expression: NotRequired[EvaluationFormItemEnablementExpressionDict]
    condition: NotRequired[EvaluationFormItemEnablementConditionDict]

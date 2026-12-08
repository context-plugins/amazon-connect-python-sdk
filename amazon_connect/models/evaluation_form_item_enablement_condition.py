from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.operator_amazon_connect_service_contact_evaluations_api import (
    OperatorAmazonConnectServiceContactEvaluationsApiOrStr,
)
from .evaluation_form_item_enablement_condition_operand import (
    EvaluationFormItemEnablementConditionOperand,
    EvaluationFormItemEnablementConditionOperandDict,
)


class EvaluationFormItemEnablementCondition(SdkBaseModel):
    operands: list[EvaluationFormItemEnablementConditionOperand] = Field(alias="Operands")
    """Operands of the enablement condition."""

    operator: Optional[OperatorAmazonConnectServiceContactEvaluationsApiOrStr] = Field(default=UNSET, alias="Operator")
    """The operator to be used to be applied to operands if more than one provided."""


class EvaluationFormItemEnablementConditionDict(TypedDict):
    operands: list[EvaluationFormItemEnablementConditionOperandDict]
    operator: NotRequired[OperatorAmazonConnectServiceContactEvaluationsApiOrStr]

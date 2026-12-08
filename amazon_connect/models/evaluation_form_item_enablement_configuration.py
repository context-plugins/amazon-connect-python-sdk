from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action import ActionOrStr
from .enums.default_action import DefaultActionOrStr
from .evaluation_form_item_enablement_condition import (
    EvaluationFormItemEnablementCondition,
    EvaluationFormItemEnablementConditionDict,
)


class EvaluationFormItemEnablementConfiguration(SdkBaseModel):
    condition: EvaluationFormItemEnablementCondition = Field(alias="Condition")
    action: ActionOrStr = Field(alias="Action")
    """An enablement action that if condition is satisfied."""

    default_action: Optional[DefaultActionOrStr] = Field(default=UNSET, alias="DefaultAction")
    """An enablement action that if condition is not satisfied."""


class EvaluationFormItemEnablementConfigurationDict(TypedDict):
    condition: EvaluationFormItemEnablementConditionDict
    action: ActionOrStr
    default_action: NotRequired[DefaultActionOrStr]

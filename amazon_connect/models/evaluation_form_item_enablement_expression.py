from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.comparator import ComparatorOrStr
from .evaluation_form_item_enablement_source import (
    EvaluationFormItemEnablementSource,
    EvaluationFormItemEnablementSourceDict,
)
from .evaluation_form_item_enablement_source_value import (
    EvaluationFormItemEnablementSourceValue,
    EvaluationFormItemEnablementSourceValueDict,
)


class EvaluationFormItemEnablementExpression(SdkBaseModel):
    source: EvaluationFormItemEnablementSource = Field(alias="Source")
    values: list[EvaluationFormItemEnablementSourceValue] = Field(alias="Values")
    """A list of values from source item."""

    comparator: ComparatorOrStr = Field(alias="Comparator")
    """A comparator to be used against list of values."""


class EvaluationFormItemEnablementExpressionDict(TypedDict):
    source: EvaluationFormItemEnablementSourceDict
    values: list[EvaluationFormItemEnablementSourceValueDict]
    comparator: ComparatorOrStr

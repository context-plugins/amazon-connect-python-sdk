from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.label import LabelOrStr


class NumericQuestionPropertyValueAutomation(SdkBaseModel):
    label: LabelOrStr = Field(alias="Label")
    """The property label of the automation."""


class NumericQuestionPropertyValueAutomationDict(TypedDict):
    label: LabelOrStr

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.operator import OperatorOrStr


class ProfileThreshold(SdkBaseModel):
    value: str = Field(alias="Value")
    """The value of the threshold."""

    operator: OperatorOrStr = Field(alias="Operator")
    """The operator of the threshold."""


class ProfileThresholdDict(TypedDict):
    value: str
    operator: OperatorOrStr

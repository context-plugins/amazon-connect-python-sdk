from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.action_type import ActionTypeOrStr


class ActionSummary(SdkBaseModel):
    action_type: ActionTypeOrStr = Field(alias="ActionType")
    """The action type."""


class ActionSummaryDict(TypedDict):
    action_type: ActionTypeOrStr

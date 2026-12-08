from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.behavior_type import BehaviorTypeOrStr


class CrossChannelBehavior(SdkBaseModel):
    behavior_type: BehaviorTypeOrStr = Field(alias="BehaviorType")
    """Specifies the other channels that can be routed to an agent handling their current channel."""


class CrossChannelBehaviorDict(TypedDict):
    behavior_type: BehaviorTypeOrStr

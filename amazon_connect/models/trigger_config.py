from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trigger_type import TriggerTypeOrStr
from .trigger_properties import TriggerProperties, TriggerPropertiesDict


class TriggerConfig(SdkBaseModel):
    trigger_type: TriggerTypeOrStr = Field(alias="TriggerType")
    """Specifies the type of flow trigger. It can be OnDemand, Scheduled, or Event."""

    trigger_properties: Optional[TriggerProperties] = Field(default=UNSET, alias="TriggerProperties")


class TriggerConfigDict(TypedDict):
    trigger_type: TriggerTypeOrStr
    trigger_properties: NotRequired[TriggerPropertiesDict]

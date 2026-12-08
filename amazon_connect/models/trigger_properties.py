from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_trigger_properties import ScheduledTriggerProperties, ScheduledTriggerPropertiesDict


class TriggerProperties(SdkBaseModel):
    scheduled: Optional[ScheduledTriggerProperties] = Field(default=UNSET, alias="Scheduled")


class TriggerPropertiesDict(TypedDict):
    scheduled: NotRequired[ScheduledTriggerPropertiesDict]

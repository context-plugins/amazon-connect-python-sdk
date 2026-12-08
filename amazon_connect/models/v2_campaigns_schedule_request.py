from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .schedule import Schedule, ScheduleDict


class V2CampaignsScheduleRequest(SdkBaseModel):
    schedule: Schedule


class V2CampaignsScheduleRequestDict(TypedDict):
    schedule: ScheduleDict

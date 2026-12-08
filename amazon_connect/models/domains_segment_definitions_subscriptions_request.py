from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schedule_configuration import ScheduleConfiguration, ScheduleConfigurationDict


class DomainsSegmentDefinitionsSubscriptionsRequest(SdkBaseModel):
    schedule_configuration: Optional[ScheduleConfiguration] = Field(default=UNSET, alias="ScheduleConfiguration")


class DomainsSegmentDefinitionsSubscriptionsRequestDict(TypedDict):
    schedule_configuration: NotRequired[ScheduleConfigurationDict]

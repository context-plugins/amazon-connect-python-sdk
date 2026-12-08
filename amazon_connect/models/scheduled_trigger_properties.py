from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.data_pull_mode import DataPullModeOrStr


class ScheduledTriggerProperties(SdkBaseModel):
    schedule_expression: str = Field(alias="ScheduleExpression")
    """The scheduling expression that determines the rate at which the schedule will run, for example rate (5
    minutes)."""

    data_pull_mode: Optional[DataPullModeOrStr] = Field(default=UNSET, alias="DataPullMode")
    """Specifies whether a scheduled flow has an incremental data transfer or a complete data transfer for each flow
    run."""

    schedule_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ScheduleStartTime")
    """Specifies the scheduled start time for a scheduled-trigger flow."""

    schedule_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ScheduleEndTime")
    """Specifies the scheduled end time for a scheduled-trigger flow."""

    timezone: Optional[str] = Field(default=UNSET, alias="Timezone")
    """Specifies the time zone used when referring to the date and time of a scheduled-triggered flow, such as
    America/New_York."""

    schedule_offset: Optional[int] = Field(default=UNSET, alias="ScheduleOffset")
    """Specifies the optional offset that is added to the time interval for a schedule-triggered flow."""

    first_execution_from: Optional[RFC3339DateTime] = Field(default=UNSET, alias="FirstExecutionFrom")
    """Specifies the date range for the records to import from the connector in the first flow run."""


class ScheduledTriggerPropertiesDict(TypedDict):
    schedule_expression: str
    data_pull_mode: NotRequired[DataPullModeOrStr]
    schedule_start_time: NotRequired[RFC3339DateTime]
    schedule_end_time: NotRequired[RFC3339DateTime]
    timezone: NotRequired[str]
    schedule_offset: NotRequired[int]
    first_execution_from: NotRequired[RFC3339DateTime]

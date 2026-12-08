from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.day_of_the_week import DayOfTheWeekOrStr


class JobSchedule(SdkBaseModel):
    day_of_the_week: DayOfTheWeekOrStr = Field(alias="DayOfTheWeek")
    """The day when the Identity Resolution Job should run every week."""

    time: str = Field(alias="Time")
    """The time when the Identity Resolution Job should run every week."""


class JobScheduleDict(TypedDict):
    day_of_the_week: DayOfTheWeekOrStr
    time: str

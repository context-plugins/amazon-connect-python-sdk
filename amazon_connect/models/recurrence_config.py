from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .recurrence_pattern import RecurrencePattern, RecurrencePatternDict


class RecurrenceConfig(SdkBaseModel):
    recurrence_pattern: RecurrencePattern = Field(alias="RecurrencePattern")


class RecurrenceConfigDict(TypedDict):
    recurrence_pattern: RecurrencePatternDict

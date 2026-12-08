from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AppIntegrationsScheduleConfiguration(SdkBaseModel):
    first_execution_from: Optional[str] = Field(default=UNSET, alias="FirstExecutionFrom")
    """The start date for objects to import in the first flow run as an Unix/epoch timestamp in milliseconds or in
    ISO-8601 format."""

    object_: Optional[str] = Field(default=UNSET, alias="Object")
    """The name of the object to pull from the data source."""

    schedule_expression: str = Field(alias="ScheduleExpression")
    """How often the data should be pulled from data source."""


class AppIntegrationsScheduleConfigurationDict(TypedDict):
    first_execution_from: NotRequired[str]
    object_: NotRequired[str]
    schedule_expression: str

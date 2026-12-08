from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hours_of_operation_config import HoursOfOperationConfig, HoursOfOperationConfigDict


class HoursOfOperationsRequestUpdateHoursOfOperation(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the hours of operation."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the hours of operation."""

    time_zone: Optional[str] = Field(default=UNSET, alias="TimeZone")
    """The time zone of the hours of operation."""

    config: Optional[list[HoursOfOperationConfig]] = Field(default=UNSET, alias="Config")
    """Configuration information of the hours of operation."""


class HoursOfOperationsRequestUpdateHoursOfOperationDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    time_zone: NotRequired[str]
    config: NotRequired[list[HoursOfOperationConfigDict]]

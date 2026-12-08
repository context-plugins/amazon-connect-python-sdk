from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hours_of_operation_config import HoursOfOperationConfig, HoursOfOperationConfigDict
from .parent_hours_of_operation_config import ParentHoursOfOperationConfig, ParentHoursOfOperationConfigDict


class HoursOfOperationsRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the hours of operation."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the hours of operation."""

    time_zone: str = Field(alias="TimeZone")
    """The time zone of the hours of operation."""

    config: list[HoursOfOperationConfig] = Field(alias="Config")
    """Configuration information for the hours of operation: day, start time, and end time."""

    parent_hours_of_operation_configs: Optional[list[ParentHoursOfOperationConfig]] = Field(
        default=UNSET, alias="ParentHoursOfOperationConfigs"
    )
    """Configuration for parent hours of operations. Eg: ResourceArn. For more information about parent hours of
    operations, see Link overrides from different hours of operation in the Administrator Guide."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class HoursOfOperationsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    time_zone: str
    config: list[HoursOfOperationConfigDict]
    parent_hours_of_operation_configs: NotRequired[list[ParentHoursOfOperationConfigDict]]
    tags: NotRequired[dict[str, str]]

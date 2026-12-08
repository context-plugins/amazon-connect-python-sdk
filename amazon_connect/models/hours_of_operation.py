from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .hours_of_operation_config import HoursOfOperationConfig, HoursOfOperationConfigDict
from .hours_of_operations_identifier import HoursOfOperationsIdentifier, HoursOfOperationsIdentifierDict


class HoursOfOperation(SdkBaseModel):
    hours_of_operation_id: Optional[str] = Field(default=UNSET, alias="HoursOfOperationId")
    """The identifier for the hours of operation."""

    hours_of_operation_arn: Optional[str] = Field(default=UNSET, alias="HoursOfOperationArn")
    """The Amazon Resource Name (ARN) for the hours of operation."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name for the hours of operation."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the hours of operation."""

    time_zone: Optional[str] = Field(default=UNSET, alias="TimeZone")
    """The time zone for the hours of operation."""

    config: Optional[list[HoursOfOperationConfig]] = Field(default=UNSET, alias="Config")
    """Configuration information for the hours of operation."""

    parent_hours_of_operations: Optional[list[HoursOfOperationsIdentifier]] = Field(
        default=UNSET, alias="ParentHoursOfOperations"
    )
    """Information about parent hours of operations."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class HoursOfOperationDict(TypedDict):
    hours_of_operation_id: NotRequired[str]
    hours_of_operation_arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    time_zone: NotRequired[str]
    config: NotRequired[list[HoursOfOperationConfigDict]]
    parent_hours_of_operations: NotRequired[list[HoursOfOperationsIdentifierDict]]
    tags: NotRequired[dict[str, str]]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]

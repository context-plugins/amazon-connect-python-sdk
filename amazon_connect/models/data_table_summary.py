from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DataTableSummary(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The summary's name."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The summary's ID."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The summary's ARN."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The summary's last modified time."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The summary's last modified region."""


class DataTableSummaryDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
    arn: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]

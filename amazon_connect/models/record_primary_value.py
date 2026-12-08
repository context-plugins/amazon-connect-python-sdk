from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .primary_value_response import PrimaryValueResponse, PrimaryValueResponseDict


class RecordPrimaryValue(SdkBaseModel):
    record_id: Optional[str] = Field(default=UNSET, alias="RecordId")
    """The value's record ID."""

    primary_values: Optional[list[PrimaryValueResponse]] = Field(default=UNSET, alias="PrimaryValues")
    """The value's primary values."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The value's last modified time."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The value's last modified region."""


class RecordPrimaryValueDict(TypedDict):
    record_id: NotRequired[str]
    primary_values: NotRequired[list[PrimaryValueResponseDict]]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]

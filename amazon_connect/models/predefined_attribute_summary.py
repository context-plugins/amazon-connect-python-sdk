from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PredefinedAttributeSummary(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the predefined attribute."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """Last modified time."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """Last modified region."""


class PredefinedAttributeSummaryDict(TypedDict):
    name: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]

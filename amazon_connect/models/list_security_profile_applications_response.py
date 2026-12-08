from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .application import Application, ApplicationDict


class ListSecurityProfileApplicationsResponse(SdkBaseModel):
    applications: Optional[list[Application]] = Field(default=UNSET, alias="Applications")
    """A list of the third-party application's metadata."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class ListSecurityProfileApplicationsResponseDict(TypedDict):
    applications: NotRequired[list[ApplicationDict]]
    next_token: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]

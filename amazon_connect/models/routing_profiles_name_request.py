from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoutingProfilesNameRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the routing profile. Must not be more than 127 characters."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the routing profile. Must not be more than 250 characters."""


class RoutingProfilesNameRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]

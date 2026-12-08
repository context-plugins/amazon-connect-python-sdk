from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UsersRoutingProfileRequest(SdkBaseModel):
    routing_profile_id: str = Field(alias="RoutingProfileId")
    """The identifier of the routing profile for the user."""


class UsersRoutingProfileRequestDict(TypedDict):
    routing_profile_id: str

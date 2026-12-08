from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UsersSecurityProfilesRequest(SdkBaseModel):
    security_profile_ids: list[str] = Field(alias="SecurityProfileIds")
    """The identifiers of the security profiles for the user."""


class UsersSecurityProfilesRequestDict(TypedDict):
    security_profile_ids: list[str]

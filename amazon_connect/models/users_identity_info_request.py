from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .user_identity_info import UserIdentityInfo, UserIdentityInfoDict


class UsersIdentityInfoRequest(SdkBaseModel):
    identity_info: UserIdentityInfo = Field(alias="IdentityInfo")


class UsersIdentityInfoRequestDict(TypedDict):
    identity_info: UserIdentityInfoDict

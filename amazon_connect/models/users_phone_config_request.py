from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .user_phone_config import UserPhoneConfig, UserPhoneConfigDict


class UsersPhoneConfigRequest(SdkBaseModel):
    phone_config: UserPhoneConfig = Field(alias="PhoneConfig")


class UsersPhoneConfigRequestDict(TypedDict):
    phone_config: UserPhoneConfigDict

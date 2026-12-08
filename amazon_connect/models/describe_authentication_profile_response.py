from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_profile import AuthenticationProfile, AuthenticationProfileDict


class DescribeAuthenticationProfileResponse(SdkBaseModel):
    authentication_profile: Optional[AuthenticationProfile] = Field(default=UNSET, alias="AuthenticationProfile")


class DescribeAuthenticationProfileResponseDict(TypedDict):
    authentication_profile: NotRequired[AuthenticationProfileDict]

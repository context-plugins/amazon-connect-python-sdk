from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_profile import SecurityProfile, SecurityProfileDict


class DescribeSecurityProfileResponse(SdkBaseModel):
    security_profile: Optional[SecurityProfile] = Field(default=UNSET, alias="SecurityProfile")


class DescribeSecurityProfileResponseDict(TypedDict):
    security_profile: NotRequired[SecurityProfileDict]

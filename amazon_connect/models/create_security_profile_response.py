from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateSecurityProfileResponse(SdkBaseModel):
    security_profile_id: Optional[str] = Field(default=UNSET, alias="SecurityProfileId")
    """The identifier for the security profle."""

    security_profile_arn: Optional[str] = Field(default=UNSET, alias="SecurityProfileArn")
    """The Amazon Resource Name (ARN) for the security profile."""


class CreateSecurityProfileResponseDict(TypedDict):
    security_profile_id: NotRequired[str]
    security_profile_arn: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateRoutingProfileResponse(SdkBaseModel):
    routing_profile_arn: Optional[str] = Field(default=UNSET, alias="RoutingProfileArn")
    """The Amazon Resource Name (ARN) of the routing profile."""

    routing_profile_id: Optional[str] = Field(default=UNSET, alias="RoutingProfileId")
    """The identifier of the routing profile."""


class CreateRoutingProfileResponseDict(TypedDict):
    routing_profile_arn: NotRequired[str]
    routing_profile_id: NotRequired[str]

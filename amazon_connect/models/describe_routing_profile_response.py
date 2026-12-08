from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .routing_profile import RoutingProfile, RoutingProfileDict


class DescribeRoutingProfileResponse(SdkBaseModel):
    routing_profile: Optional[RoutingProfile] = Field(default=UNSET, alias="RoutingProfile")


class DescribeRoutingProfileResponseDict(TypedDict):
    routing_profile: NotRequired[RoutingProfileDict]

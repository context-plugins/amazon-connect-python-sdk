from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_config import InstanceConfig, InstanceConfigDict


class GetConnectInstanceConfigResponse(SdkBaseModel):
    connect_instance_config: Optional[InstanceConfig] = Field(default=UNSET, alias="connectInstanceConfig")


class GetConnectInstanceConfigResponseDict(TypedDict):
    connect_instance_config: NotRequired[InstanceConfigDict]

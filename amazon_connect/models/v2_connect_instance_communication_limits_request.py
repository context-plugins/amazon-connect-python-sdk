from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .instance_communication_limits_config import (
    InstanceCommunicationLimitsConfig,
    InstanceCommunicationLimitsConfigDict,
)


class V2ConnectInstanceCommunicationLimitsRequest(SdkBaseModel):
    communication_limits_config: InstanceCommunicationLimitsConfig = Field(alias="communicationLimitsConfig")


class V2ConnectInstanceCommunicationLimitsRequestDict(TypedDict):
    communication_limits_config: InstanceCommunicationLimitsConfigDict

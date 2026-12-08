from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_communication_limits_config import (
    InstanceCommunicationLimitsConfig,
    InstanceCommunicationLimitsConfigDict,
)


class GetInstanceCommunicationLimitsResponse(SdkBaseModel):
    communication_limits_config: Optional[InstanceCommunicationLimitsConfig] = Field(
        default=UNSET, alias="communicationLimitsConfig"
    )


class GetInstanceCommunicationLimitsResponseDict(TypedDict):
    communication_limits_config: NotRequired[InstanceCommunicationLimitsConfigDict]

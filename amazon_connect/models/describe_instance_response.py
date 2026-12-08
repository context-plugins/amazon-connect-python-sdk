from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance import Instance, InstanceDict
from .replication_configuration import ReplicationConfiguration, ReplicationConfigurationDict


class DescribeInstanceResponse(SdkBaseModel):
    instance: Optional[Instance] = Field(default=UNSET, alias="Instance")
    replication_configuration: Optional[ReplicationConfiguration] = Field(
        default=UNSET, alias="ReplicationConfiguration"
    )


class DescribeInstanceResponseDict(TypedDict):
    instance: NotRequired[InstanceDict]
    replication_configuration: NotRequired[ReplicationConfigurationDict]

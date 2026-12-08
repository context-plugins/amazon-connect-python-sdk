from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TrafficDistributionGroupUserRequest(SdkBaseModel):
    user_id: str = Field(alias="UserId")
    """The identifier of the user account. This can be the ID or the ARN of the user."""

    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""


class TrafficDistributionGroupUserRequestDict(TypedDict):
    user_id: str
    instance_id: str

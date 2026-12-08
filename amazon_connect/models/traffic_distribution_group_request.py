from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TrafficDistributionGroupRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name for the traffic distribution group."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the traffic distribution group."""

    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance that has been replicated. You can find the instanceId in the ARN
    of the instance."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class TrafficDistributionGroupRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    instance_id: str
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]

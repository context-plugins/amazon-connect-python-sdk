from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReplicationFinding(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the resource that the finding is for."""

    id: str = Field(alias="Id")
    """The identifier of the resource that the finding is for."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Amazon Web Services Region that the finding was detected in."""

    resource_type: str = Field(alias="ResourceType")
    """The type of resource that the finding is for, such as QUEUE or ROUTING_PROFILE."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the resource that the finding is for."""

    operation: Optional[str] = Field(default=UNSET, alias="Operation")
    """The replication operation that produced the finding, such as a create, update, or delete of the resource."""

    reference_code: Optional[str] = Field(default=UNSET, alias="ReferenceCode")
    """A stable code that identifies the class of the finding. Use this code to look up the recommended steps to resolve
    the finding."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A human-readable description of the finding and the action, if any, required to resolve it."""


class ReplicationFindingDict(TypedDict):
    arn: str
    id: str
    region: NotRequired[str]
    resource_type: str
    name: NotRequired[str]
    operation: NotRequired[str]
    reference_code: NotRequired[str]
    message: NotRequired[str]

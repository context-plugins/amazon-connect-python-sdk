from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SecurityKey(SdkBaseModel):
    association_id: Optional[str] = Field(default=UNSET, alias="AssociationId")
    """The existing association identifier that uniquely identifies the resource type and storage config for the given
    instance ID."""

    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key of the security key."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """When the security key was created."""


class SecurityKeyDict(TypedDict):
    association_id: NotRequired[str]
    key: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]

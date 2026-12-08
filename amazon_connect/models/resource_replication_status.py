from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceReplicationStatus(SdkBaseModel):
    region: str = Field(alias="Region")
    """The Amazon Web Services Region that the replication status applies to."""

    status: str = Field(alias="Status")
    """The replication status of the resource type in the Region, such as ENABLED, BLOCKED, or DISABLED."""


class ResourceReplicationStatusDict(TypedDict):
    region: str
    status: str

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.replication_status import ReplicationStatusOrStr


class ReplicationStatusSummary(SdkBaseModel):
    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Amazon Web Services Region. This can be either the source or the replica Region, depending where it appears
    in the summary list."""

    replication_status: Optional[ReplicationStatusOrStr] = Field(default=UNSET, alias="ReplicationStatus")
    """The state of the replication."""

    replication_status_reason: Optional[str] = Field(default=UNSET, alias="ReplicationStatusReason")
    """A description of the replication status. Use this information to resolve any issues that are preventing the
    successful replication of your Connect Customer instance to another Region."""


class ReplicationStatusSummaryDict(TypedDict):
    region: NotRequired[str]
    replication_status: NotRequired[ReplicationStatusOrStr]
    replication_status_reason: NotRequired[str]

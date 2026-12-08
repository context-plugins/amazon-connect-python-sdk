from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_status_summary import ReplicationStatusSummary, ReplicationStatusSummaryDict


class ReplicationConfiguration(SdkBaseModel):
    replication_status_summary_list: Optional[list[ReplicationStatusSummary]] = Field(
        default=UNSET, alias="ReplicationStatusSummaryList"
    )
    """A list of replication status summaries. The summaries contain details about the replication of configuration
    information for Connect Customer resources, for each Amazon Web Services Region."""

    source_region: Optional[str] = Field(default=UNSET, alias="SourceRegion")
    """The Amazon Web Services Region where the source Connect Customer instance was created. This is the Region where
    the ReplicateInstance API was called to start the replication process."""

    global_sign_in_endpoint: Optional[str] = Field(default=UNSET, alias="GlobalSignInEndpoint")
    """The URL that is used to sign-in to your Connect Customer instance according to your traffic distribution group
    configuration. For more information about sign-in and traffic distribution groups, see Important things to know in
    the Create traffic distribution groups topic in the Connect Customer Administrator Guide."""


class ReplicationConfigurationDict(TypedDict):
    replication_status_summary_list: NotRequired[list[ReplicationStatusSummaryDict]]
    source_region: NotRequired[str]
    global_sign_in_endpoint: NotRequired[str]

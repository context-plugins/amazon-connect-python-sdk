from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .approximate_drifted_resource_count import ApproximateDriftedResourceCount, ApproximateDriftedResourceCountDict
from .replication_finding import ReplicationFinding, ReplicationFindingDict
from .resource_replication_status import ResourceReplicationStatus, ResourceReplicationStatusDict


class ListReplicationFindingsResponse(SdkBaseModel):
    replication_findings_list: list[ReplicationFinding] = Field(alias="ReplicationFindingsList")
    """A list of replication findings for the requested resource type. Only findings that require your action are
    returned, so this list can be empty even when a drift count is nonzero. Results are paginated."""

    approximate_drifted_resource_counts: Optional[list[ApproximateDriftedResourceCount]] = Field(
        default=UNSET, alias="ApproximateDriftedResourceCounts"
    )
    """The approximate number of resources of the requested type that are not yet in sync, reported per Amazon Web
    Services Region. This count is independent of ReplicationFindingsList and can be higher than the number of findings
    returned. It is eventually consistent and can lag the current state of the instance. Each entry is the
    ApproximateDriftedResourceCount for one Region; a Region appears only when its count has been computed."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for retrieving the next page of ReplicationFindingsList."""

    resource_replication_statuses: Optional[list[ResourceReplicationStatus]] = Field(
        default=UNSET, alias="ResourceReplicationStatuses"
    )
    """The replication status of the requested resource type in each Amazon Web Services Region across which the Connect
    Customer instance is deployed for Global Resiliency, with one entry per Region. This set describes the overall
    replication state for the request and is returned in full on every page of results, so it does not change as you
    paginate."""


class ListReplicationFindingsResponseDict(TypedDict):
    replication_findings_list: list[ReplicationFindingDict]
    approximate_drifted_resource_counts: NotRequired[list[ApproximateDriftedResourceCountDict]]
    next_token: NotRequired[str]
    resource_replication_statuses: NotRequired[list[ResourceReplicationStatusDict]]

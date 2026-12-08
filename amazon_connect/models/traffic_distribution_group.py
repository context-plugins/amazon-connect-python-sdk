from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_traffic_distribution_group_summary import StatusTrafficDistributionGroupSummaryOrStr


class TrafficDistributionGroup(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the traffic distribution group. This can be the ID or the ARN if the API is being called in the
    Region where the traffic distribution group was created. The ARN must be provided if the call is from the replicated
    Region."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the traffic distribution group."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the traffic distribution group."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the traffic distribution group."""

    instance_arn: Optional[str] = Field(default=UNSET, alias="InstanceArn")
    """The Amazon Resource Name (ARN)."""

    status: Optional[StatusTrafficDistributionGroupSummaryOrStr] = Field(default=UNSET, alias="Status")
    """The status of the traffic distribution group. CREATION_IN_PROGRESS means the previous
    CreateTrafficDistributionGroup operation is still in progress and has not yet completed. ACTIVE means the previous
    CreateTrafficDistributionGroup operation has succeeded. CREATION_FAILED indicates that the previous
    CreateTrafficDistributionGroup operation has failed. PENDING_DELETION means the previous
    DeleteTrafficDistributionGroup operation is still in progress and has not yet completed. DELETION_FAILED means the
    previous DeleteTrafficDistributionGroup operation has failed. UPDATE_IN_PROGRESS means the prev"""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    is_default: Optional[bool] = Field(default=UNSET, alias="IsDefault")
    """Whether this is the default traffic distribution group created during instance replication. The default traffic
    distribution group cannot be deleted by the DeleteTrafficDistributionGroup API. The default traffic distribution
    group is deleted as part of the process for deleting a replica. The SignInConfig distribution is available only on a
    default TrafficDistributionGroup (see the IsDefault parameter in the TrafficDistributionGroup data type). If you
    call UpdateTrafficDistribution with a modified SignInConfig and a non-default TrafficDistributionGroup, an
    InvalidRequestException is returned."""


class TrafficDistributionGroupDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    instance_arn: NotRequired[str]
    status: NotRequired[StatusTrafficDistributionGroupSummaryOrStr]
    tags: NotRequired[dict[str, str]]
    is_default: NotRequired[bool]

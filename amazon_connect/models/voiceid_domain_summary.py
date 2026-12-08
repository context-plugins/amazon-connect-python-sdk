from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .server_side_encryption_configuration import (
    ServerSideEncryptionConfiguration,
    ServerSideEncryptionConfigurationDict,
)
from .server_side_encryption_update_details import (
    ServerSideEncryptionUpdateDetails,
    ServerSideEncryptionUpdateDetailsDict,
)
from .watchlist_details import WatchlistDetails, WatchlistDetailsDict


class VoiceidDomainSummary(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="DomainId")
    """The identifier of the domain."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) for the domain."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The client-provided name for the domain."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the domain."""

    domain_status: Optional[str] = Field(default=UNSET, alias="DomainStatus")
    """The current status of the domain."""

    server_side_encryption_configuration: Optional[ServerSideEncryptionConfiguration] = Field(
        default=UNSET, alias="ServerSideEncryptionConfiguration"
    )
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp of when the domain was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The timestamp of when the domain was last updated."""

    server_side_encryption_update_details: Optional[ServerSideEncryptionUpdateDetails] = Field(
        default=UNSET, alias="ServerSideEncryptionUpdateDetails"
    )
    watchlist_details: Optional[WatchlistDetails] = Field(default=UNSET, alias="WatchlistDetails")


class VoiceidDomainSummaryDict(TypedDict):
    domain_id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    domain_status: NotRequired[str]
    server_side_encryption_configuration: NotRequired[ServerSideEncryptionConfigurationDict]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    server_side_encryption_update_details: NotRequired[ServerSideEncryptionUpdateDetailsDict]
    watchlist_details: NotRequired[WatchlistDetailsDict]

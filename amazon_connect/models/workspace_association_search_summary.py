from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkspaceAssociationSearchSummary(SdkBaseModel):
    workspace_id: Optional[str] = Field(default=UNSET, alias="WorkspaceId")
    """The identifier of the workspace."""

    workspace_arn: Optional[str] = Field(default=UNSET, alias="WorkspaceArn")
    """The Amazon Resource Name (ARN) of the workspace."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The identifier of the associated resource (user or routing profile)."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the associated resource."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of resource associated with the workspace. Valid values are: USER and ROUTING_PROFILE."""

    resource_name: Optional[str] = Field(default=UNSET, alias="ResourceName")
    """The name of the associated resource."""


class WorkspaceAssociationSearchSummaryDict(TypedDict):
    workspace_id: NotRequired[str]
    workspace_arn: NotRequired[str]
    resource_id: NotRequired[str]
    resource_arn: NotRequired[str]
    resource_type: NotRequired[str]
    resource_name: NotRequired[str]

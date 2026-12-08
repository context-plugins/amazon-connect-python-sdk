from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.visibility import VisibilityOrStr


class WorkspaceSearchSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier of the workspace."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the workspace."""

    visibility: Optional[VisibilityOrStr] = Field(default=UNSET, alias="Visibility")
    """The visibility setting of the workspace."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the workspace."""

    title: Optional[str] = Field(default=UNSET, alias="Title")
    """The title displayed for the workspace."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the workspace."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when the workspace was created."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the workspace."""


class WorkspaceSearchSummaryDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    visibility: NotRequired[VisibilityOrStr]
    description: NotRequired[str]
    title: NotRequired[str]
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]

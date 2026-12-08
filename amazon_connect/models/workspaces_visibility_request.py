from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.visibility_workspaces_visibility_request import VisibilityWorkspacesVisibilityRequestOrStr


class WorkspacesVisibilityRequest(SdkBaseModel):
    visibility: VisibilityWorkspacesVisibilityRequestOrStr = Field(alias="Visibility")
    """The visibility setting for the workspace. Valid values are: ALL (available to all users), ASSIGNED (available
    only to assigned users and routing profiles), and NONE (not visible to any users)."""


class WorkspacesVisibilityRequestDict(TypedDict):
    visibility: VisibilityWorkspacesVisibilityRequestOrStr

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateWorkspaceResponse(SdkBaseModel):
    workspace_id: str = Field(alias="WorkspaceId")
    """The identifier of the workspace."""

    workspace_arn: str = Field(alias="WorkspaceArn")
    """The Amazon Resource Name (ARN) of the workspace."""


class CreateWorkspaceResponseDict(TypedDict):
    workspace_id: str
    workspace_arn: str

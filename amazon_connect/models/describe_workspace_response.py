from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .workspace import Workspace, WorkspaceDict


class DescribeWorkspaceResponse(SdkBaseModel):
    workspace: Workspace = Field(alias="Workspace")


class DescribeWorkspaceResponseDict(TypedDict):
    workspace: WorkspaceDict

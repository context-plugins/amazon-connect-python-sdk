from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WorkspacesAssociateRequest(SdkBaseModel):
    resource_arns: list[str] = Field(alias="ResourceArns")
    """The Amazon Resource Names (ARNs) of the resources to associate with the workspace. Valid resource types are users
    and routing profiles."""


class WorkspacesAssociateRequestDict(TypedDict):
    resource_arns: list[str]

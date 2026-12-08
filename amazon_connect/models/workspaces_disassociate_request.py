from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WorkspacesDisassociateRequest(SdkBaseModel):
    resource_arns: list[str] = Field(alias="ResourceArns")
    """The Amazon Resource Names (ARNs) of the resources to disassociate from the workspace."""


class WorkspacesDisassociateRequestDict(TypedDict):
    resource_arns: list[str]

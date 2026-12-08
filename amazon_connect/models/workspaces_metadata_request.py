from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkspacesMetadataRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the workspace."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the workspace."""

    title: Optional[str] = Field(default=UNSET, alias="Title")
    """The title displayed for the workspace."""


class WorkspacesMetadataRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    title: NotRequired[str]

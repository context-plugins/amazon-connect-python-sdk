from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_view_version_summary import TypeViewVersionSummaryOrStr


class ViewVersionSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the view version."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the view version."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the view version."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the view version."""

    type_: Optional[TypeViewVersionSummaryOrStr] = Field(default=UNSET, alias="Type")
    """The type of the view version."""

    version: Optional[int] = Field(default=UNSET, alias="Version")
    """The sequentially incremented version of the view version."""

    version_description: Optional[str] = Field(default=UNSET, alias="VersionDescription")
    """The description of the view version."""


class ViewVersionSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    description: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeViewVersionSummaryOrStr]
    version: NotRequired[int]
    version_description: NotRequired[str]

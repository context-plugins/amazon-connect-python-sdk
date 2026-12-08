from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.layout_type import LayoutTypeOrStr


class UpdateDomainLayoutResponse(SdkBaseModel):
    layout_definition_name: Optional[str] = Field(default=UNSET, alias="LayoutDefinitionName")
    """The unique name of the layout."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the layout"""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of the layout"""

    is_default: Optional[bool] = Field(default=UNSET, alias="IsDefault")
    """If set to true for a layout, this layout will be used by default to view data. If set to false, then the layout
    will not be used by default, but it can be used to view data by explicitly selecting it in the console."""

    layout_type: Optional[LayoutTypeOrStr] = Field(default=UNSET, alias="LayoutType")
    """The type of layout that can be used to view data under a Customer Profiles domain."""

    layout: Optional[str] = Field(default=UNSET, alias="Layout")
    """A customizable layout that can be used to view data under a Customer Profiles domain."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version used to create layout."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp of when the layout was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The timestamp of when the layout was most recently updated."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class UpdateDomainLayoutResponseDict(TypedDict):
    layout_definition_name: NotRequired[str]
    description: NotRequired[str]
    display_name: NotRequired[str]
    is_default: NotRequired[bool]
    layout_type: NotRequired[LayoutTypeOrStr]
    layout: NotRequired[str]
    version: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]

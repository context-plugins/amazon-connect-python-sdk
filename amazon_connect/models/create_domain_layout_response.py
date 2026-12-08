from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CreateDomainLayoutResponse(SdkBaseModel):
    layout_definition_name: str = Field(alias="LayoutDefinitionName")
    """The unique name of the layout."""

    description: str = Field(alias="Description")
    """The description of the layout"""

    display_name: str = Field(alias="DisplayName")
    """The display name of the layout"""

    is_default: Optional[bool] = Field(default=UNSET, alias="IsDefault")
    """If set to true for a layout, this layout will be used by default to view data. If set to false, then the layout
    will not be used by default, but it can be used to view data by explicitly selecting it in the console."""

    layout_type: Literal["PROFILE_EXPLORER"] = Field(default="PROFILE_EXPLORER", alias="LayoutType")
    """The type of layout that can be used to view data under customer profiles domain."""

    layout: str = Field(alias="Layout")
    """A customizable layout that can be used to view data under Customer Profiles domain."""

    version: str = Field(alias="Version")
    """The version used to create layout."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The timestamp of when the layout was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The timestamp of when the layout was most recently updated."""


class CreateDomainLayoutResponseDict(TypedDict):
    layout_definition_name: str
    description: str
    display_name: str
    is_default: NotRequired[bool]
    layout_type: Literal["PROFILE_EXPLORER"]
    layout: str
    version: str
    tags: NotRequired[dict[str, str]]
    created_at: RFC3339DateTime
    last_updated_at: NotRequired[RFC3339DateTime]

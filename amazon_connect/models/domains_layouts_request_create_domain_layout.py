from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainsLayoutsRequestCreateDomainLayout(SdkBaseModel):
    description: str = Field(alias="Description")
    """The description of the layout"""

    display_name: str = Field(alias="DisplayName")
    """The display name of the layout"""

    is_default: Optional[bool] = Field(default=UNSET, alias="IsDefault")
    """If set to true for a layout, this layout will be used by default to view data. If set to false, then the layout
    will not be used by default, but it can be used to view data by explicitly selecting it in the console."""

    layout_type: Literal["PROFILE_EXPLORER"] = Field(default="PROFILE_EXPLORER", alias="LayoutType")
    """The type of layout that can be used to view data under a Customer Profiles domain."""

    layout: str = Field(alias="Layout")
    """A customizable layout that can be used to view data under a Customer Profiles domain."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class DomainsLayoutsRequestCreateDomainLayoutDict(TypedDict):
    description: str
    display_name: str
    is_default: NotRequired[bool]
    layout_type: Literal["PROFILE_EXPLORER"]
    layout: str
    tags: NotRequired[dict[str, str]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.layout_type import LayoutTypeOrStr


class DomainsLayoutsRequestUpdateDomainLayout(SdkBaseModel):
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


class DomainsLayoutsRequestUpdateDomainLayoutDict(TypedDict):
    description: NotRequired[str]
    display_name: NotRequired[str]
    is_default: NotRequired[bool]
    layout_type: NotRequired[LayoutTypeOrStr]
    layout: NotRequired[str]

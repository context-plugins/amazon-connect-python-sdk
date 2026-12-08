from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .layout_sections import LayoutSections, LayoutSectionsDict


class BasicLayout(SdkBaseModel):
    top_panel: Optional[LayoutSections] = Field(default=UNSET, alias="topPanel")
    more_info: Optional[LayoutSections] = Field(default=UNSET, alias="moreInfo")


class BasicLayoutDict(TypedDict):
    top_panel: NotRequired[LayoutSectionsDict]
    more_info: NotRequired[LayoutSectionsDict]

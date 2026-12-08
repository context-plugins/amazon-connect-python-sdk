from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .layout_content import LayoutContent, LayoutContentDict


class DomainsLayoutsRequestUpdateLayout(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the layout. It must be unique per domain."""

    content: Optional[LayoutContent] = UNSET
    """Exactly one member is set."""


class DomainsLayoutsRequestUpdateLayoutDict(TypedDict):
    name: NotRequired[str]
    content: NotRequired[LayoutContentDict]

from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .layout_content import LayoutContent, LayoutContentDict


class DomainsLayoutsRequest(SdkBaseModel):
    name: str
    """The name of the layout. It must be unique for the Cases domain."""

    content: LayoutContent
    """Exactly one member is set."""


class DomainsLayoutsRequestDict(TypedDict):
    name: str
    content: LayoutContentDict

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .basic_layout import BasicLayout, BasicLayoutDict


class LayoutContent(SdkBaseModel):
    """Exactly one member is set."""

    basic: Optional[BasicLayout] = UNSET


class LayoutContentDict(TypedDict):
    basic: NotRequired[BasicLayoutDict]

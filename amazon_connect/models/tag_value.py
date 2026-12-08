from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagValue(SdkBaseModel):
    key: Optional[str] = UNSET
    """The tag key in the tag filter value."""

    value: Optional[str] = UNSET
    """The tag value in the tag filter value."""


class TagValueDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]

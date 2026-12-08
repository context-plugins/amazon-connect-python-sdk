from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagSet(SdkBaseModel):
    key: Optional[str] = UNSET
    """The tag key in the TagSet."""

    value: Optional[str] = UNSET
    """The tag value in the tagSet."""


class TagSetDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]

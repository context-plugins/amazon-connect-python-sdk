from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagCondition(SdkBaseModel):
    tag_key: Optional[str] = Field(default=UNSET, alias="TagKey")
    """The tag key in the tag condition."""

    tag_value: Optional[str] = Field(default=UNSET, alias="TagValue")
    """The tag value in the tag condition."""


class TagConditionDict(TypedDict):
    tag_key: NotRequired[str]
    tag_value: NotRequired[str]

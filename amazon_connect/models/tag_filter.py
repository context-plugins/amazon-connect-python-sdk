from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_value import TagValue, TagValueDict


class TagFilter(SdkBaseModel):
    """Exactly one member is set."""

    equal_to: Optional[TagValue] = Field(default=UNSET, alias="equalTo")


class TagFilterDict(TypedDict):
    equal_to: NotRequired[TagValueDict]

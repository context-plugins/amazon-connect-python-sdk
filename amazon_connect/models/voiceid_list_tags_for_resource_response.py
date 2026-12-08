from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class VoiceidListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The list of tags associated with the specified resource."""


class VoiceidListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[list[TagModelDict]]

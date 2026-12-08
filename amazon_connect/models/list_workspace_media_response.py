from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .media_item import MediaItem, MediaItemDict


class ListWorkspaceMediaResponse(SdkBaseModel):
    media: Optional[list[MediaItem]] = Field(default=UNSET, alias="Media")
    """A list of media assets for the workspace."""


class ListWorkspaceMediaResponseDict(TypedDict):
    media: NotRequired[list[MediaItemDict]]

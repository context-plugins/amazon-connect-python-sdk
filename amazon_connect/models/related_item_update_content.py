from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .comment_update_content import CommentUpdateContent, CommentUpdateContentDict
from .custom_update_content import CustomUpdateContent, CustomUpdateContentDict


class RelatedItemUpdateContent(SdkBaseModel):
    """Exactly one member is set."""

    comment: Optional[CommentUpdateContent] = UNSET
    custom: Optional[CustomUpdateContent] = UNSET


class RelatedItemUpdateContentDict(TypedDict):
    comment: NotRequired[CommentUpdateContentDict]
    custom: NotRequired[CustomUpdateContentDict]

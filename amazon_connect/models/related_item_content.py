from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .comment_content import CommentContent, CommentContentDict
from .connect_case_content import ConnectCaseContent, ConnectCaseContentDict
from .contact_content import ContactContent, ContactContentDict
from .custom_content import CustomContent, CustomContentDict
from .file_content import FileContent, FileContentDict
from .sla_content import SlaContent, SlaContentDict


class RelatedItemContent(SdkBaseModel):
    """Exactly one member is set."""

    contact: Optional[ContactContent] = UNSET
    comment: Optional[CommentContent] = UNSET
    file: Optional[FileContent] = UNSET
    sla: Optional[SlaContent] = UNSET
    connect_case: Optional[ConnectCaseContent] = Field(default=UNSET, alias="connectCase")
    custom: Optional[CustomContent] = UNSET


class RelatedItemContentDict(TypedDict):
    contact: NotRequired[ContactContentDict]
    comment: NotRequired[CommentContentDict]
    file: NotRequired[FileContentDict]
    sla: NotRequired[SlaContentDict]
    connect_case: NotRequired[ConnectCaseContentDict]
    custom: NotRequired[CustomContentDict]

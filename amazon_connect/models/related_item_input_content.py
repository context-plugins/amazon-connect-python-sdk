from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cases_contact import CasesContact, CasesContactDict
from .comment_content import CommentContent, CommentContentDict
from .connect_case_input_content import ConnectCaseInputContent, ConnectCaseInputContentDict
from .custom_input_content import CustomInputContent, CustomInputContentDict
from .file_content import FileContent, FileContentDict
from .sla_input_content import SlaInputContent, SlaInputContentDict


class RelatedItemInputContent(SdkBaseModel):
    """Exactly one member is set."""

    contact: Optional[CasesContact] = UNSET
    comment: Optional[CommentContent] = UNSET
    file: Optional[FileContent] = UNSET
    sla: Optional[SlaInputContent] = UNSET
    """Exactly one member is set."""

    connect_case: Optional[ConnectCaseInputContent] = Field(default=UNSET, alias="connectCase")
    custom: Optional[CustomInputContent] = UNSET


class RelatedItemInputContentDict(TypedDict):
    contact: NotRequired[CasesContactDict]
    comment: NotRequired[CommentContentDict]
    file: NotRequired[FileContentDict]
    sla: NotRequired[SlaInputContentDict]
    connect_case: NotRequired[ConnectCaseInputContentDict]
    custom: NotRequired[CustomInputContentDict]

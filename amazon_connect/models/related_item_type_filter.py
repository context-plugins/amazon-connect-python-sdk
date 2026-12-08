from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cases_contact_filter import CasesContactFilter, CasesContactFilterDict
from .connect_case_filter import ConnectCaseFilter, ConnectCaseFilterDict
from .custom_filter import CustomFilter, CustomFilterDict
from .file_filter import FileFilter, FileFilterDict
from .sla_filter import SlaFilter, SlaFilterDict


class RelatedItemTypeFilter(SdkBaseModel):
    """Exactly one member is set."""

    contact: Optional[CasesContactFilter] = UNSET
    comment: Optional[dict[str, Any]] = UNSET
    file: Optional[FileFilter] = UNSET
    sla: Optional[SlaFilter] = UNSET
    connect_case: Optional[ConnectCaseFilter] = Field(default=UNSET, alias="connectCase")
    custom: Optional[CustomFilter] = UNSET


class RelatedItemTypeFilterDict(TypedDict):
    contact: NotRequired[CasesContactFilterDict]
    comment: NotRequired[dict[str, Any]]
    file: NotRequired[FileFilterDict]
    sla: NotRequired[SlaFilterDict]
    connect_case: NotRequired[ConnectCaseFilterDict]
    custom: NotRequired[CustomFilterDict]

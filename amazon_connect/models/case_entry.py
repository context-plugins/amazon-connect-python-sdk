from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CaseEntry(SdkBaseModel):
    case_id: Optional[str] = Field(default=UNSET, alias="CaseId")
    """Unique identifier of the case in UUID format."""

    case_reference_number: Optional[str] = Field(default=UNSET, alias="CaseReferenceNumber")
    """A friendly number for the case. Reference numbers are not guaranteed to be unique."""


class CaseEntryDict(TypedDict):
    case_id: NotRequired[str]
    case_reference_number: NotRequired[str]

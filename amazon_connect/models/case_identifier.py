from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CaseIdentifier(SdkBaseModel):
    case_id: Optional[str] = Field(default=UNSET, alias="caseId")
    """The unique identifier of the case."""

    reference_number: Optional[str] = Field(default=UNSET, alias="referenceNumber")
    """The reference number of the case. Reference numbers aren't guaranteed to be unique. BatchUpdateCase and
    BatchCreateRelatedItem don't return this value."""

    reference_id: Optional[str] = Field(default=UNSET, alias="referenceId")
    """The reference ID of the case. Cases created before reference IDs were available don't have one."""


class CaseIdentifierDict(TypedDict):
    case_id: NotRequired[str]
    reference_number: NotRequired[str]
    reference_id: NotRequired[str]

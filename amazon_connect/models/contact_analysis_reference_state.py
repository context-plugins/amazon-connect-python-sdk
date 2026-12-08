from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactAnalysisReferenceState(SdkBaseModel):
    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of conversational analytics processing for the contact. Valid values: REQUESTED – Analysis has been
    requested for the contact and has not finished. COMPLETED – Analysis finished successfully. FAILED – Analysis did
    not finish successfully. See StatusReason for the cause."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """The reason for the current analysis status. This value is populated only when the status is FAILED."""


class ContactAnalysisReferenceStateDict(TypedDict):
    status: NotRequired[str]
    status_reason: NotRequired[str]

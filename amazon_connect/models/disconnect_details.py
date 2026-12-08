from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisconnectDetails(SdkBaseModel):
    potential_disconnect_issue: Optional[str] = Field(default=UNSET, alias="PotentialDisconnectIssue")
    """Indicates the potential disconnection issues for a call. This field is not populated if the service does not
    detect potential issues."""


class DisconnectDetailsDict(TypedDict):
    potential_disconnect_issue: NotRequired[str]

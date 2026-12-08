from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audit_event import AuditEvent, AuditEventDict


class GetCaseAuditEventsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. This is null if there are no more results to return."""

    audit_events: list[AuditEvent] = Field(alias="auditEvents")
    """A list of case audits where each represents a particular edit of the case."""


class GetCaseAuditEventsResponseDict(TypedDict):
    next_token: NotRequired[str]
    audit_events: list[AuditEventDict]

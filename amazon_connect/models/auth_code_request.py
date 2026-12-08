from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auth_scope import AuthScope, AuthScopeDict


class AuthCodeRequest(SdkBaseModel):
    scope: AuthScope = Field(alias="Scope")
    max_session_duration_minutes: Optional[int] = Field(default=UNSET, alias="MaxSessionDurationMinutes")
    """The maximum duration of the session, in minutes. Minimum value of 1440 (24 hours). Maximum value of 43200 (30
    days). If no value is provided, the session will expire after 400 days."""

    session_inactivity_duration_minutes: int = Field(alias="SessionInactivityDurationMinutes")
    """The duration of inactivity, in minutes, after which the session expires. Minimum value of 1440 (24 hours).
    Maximum value of 20160 (14 days)."""


class AuthCodeRequestDict(TypedDict):
    scope: AuthScopeDict
    max_session_duration_minutes: NotRequired[int]
    session_inactivity_duration_minutes: int

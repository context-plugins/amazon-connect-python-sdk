from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ParticipantCancelAuthenticationRequest(SdkBaseModel):
    session_id: str = Field(alias="SessionId")
    """The sessionId provided in the authenticationInitiated event."""


class ParticipantCancelAuthenticationRequestDict(TypedDict):
    session_id: str

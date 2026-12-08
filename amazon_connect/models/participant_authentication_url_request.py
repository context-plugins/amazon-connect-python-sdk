from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ParticipantAuthenticationUrlRequest(SdkBaseModel):
    session_id: str = Field(alias="SessionId")
    """The sessionId provided in the authenticationInitiated event."""

    redirect_uri: str = Field(alias="RedirectUri")
    """The URL where the customer will be redirected after Amazon Cognito authorizes the user."""


class ParticipantAuthenticationUrlRequestDict(TypedDict):
    session_id: str
    redirect_uri: str

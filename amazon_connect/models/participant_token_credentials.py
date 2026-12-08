from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParticipantTokenCredentials(SdkBaseModel):
    participant_token: Optional[str] = Field(default=UNSET, alias="ParticipantToken")
    """The token used by the chat participant to call CreateParticipantConnection. The participant token is valid for
    the lifetime of a chat participant."""

    expiry: Optional[str] = Field(default=UNSET, alias="Expiry")
    """The expiration of the token. It's specified in ISO 8601 format: yyyy-MM-ddThh:mm:ss.SSSZ. For example,
    2019-11-08T02:41:28.172Z."""


class ParticipantTokenCredentialsDict(TypedDict):
    participant_token: NotRequired[str]
    expiry: NotRequired[str]

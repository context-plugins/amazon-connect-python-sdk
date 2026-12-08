from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectionCredentials(SdkBaseModel):
    connection_token: Optional[str] = Field(default=UNSET, alias="ConnectionToken")
    """The connection token used by the chat participant to call the Connect Customer Participant Service."""

    expiry: Optional[str] = Field(default=UNSET, alias="Expiry")
    """The expiration of the token. It's specified in ISO 8601 format: yyyy-MM-ddThh:mm:ss.SSSZ. For example,
    2019-11-08T02:41:28.172Z."""


class ConnectionCredentialsDict(TypedDict):
    connection_token: NotRequired[str]
    expiry: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Credentials(SdkBaseModel):
    access_token: Optional[str] = Field(default=UNSET, alias="AccessToken")
    """An access token generated for a federated user to access Connect Customer."""

    access_token_expiration: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AccessTokenExpiration")
    """A token generated with an expiration time for the session a user is logged in to Connect Customer."""

    refresh_token: Optional[str] = Field(default=UNSET, alias="RefreshToken")
    """Renews a token generated for a user to access the Connect Customer instance."""

    refresh_token_expiration: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RefreshTokenExpiration")
    """Renews the expiration timer for a generated token."""


class CredentialsDict(TypedDict):
    access_token: NotRequired[str]
    access_token_expiration: NotRequired[RFC3339DateTime]
    refresh_token: NotRequired[str]
    refresh_token_expiration: NotRequired[RFC3339DateTime]

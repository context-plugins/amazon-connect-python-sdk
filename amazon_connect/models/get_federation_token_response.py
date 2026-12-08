from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .credentials import Credentials, CredentialsDict


class GetFederationTokenResponse(SdkBaseModel):
    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The identifier for the user. This can be the ID or the ARN of the user."""

    user_arn: Optional[str] = Field(default=UNSET, alias="UserArn")
    """The Amazon Resource Name (ARN) of the user."""

    credentials: Optional[Credentials] = Field(default=UNSET, alias="Credentials")
    sign_in_url: Optional[str] = Field(default=UNSET, alias="SignInUrl")
    """The URL to sign into the user's instance."""


class GetFederationTokenResponseDict(TypedDict):
    user_id: NotRequired[str]
    user_arn: NotRequired[str]
    credentials: NotRequired[CredentialsDict]
    sign_in_url: NotRequired[str]

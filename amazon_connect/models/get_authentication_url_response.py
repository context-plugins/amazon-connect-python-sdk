from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAuthenticationUrlResponse(SdkBaseModel):
    authentication_url: Optional[str] = Field(default=UNSET, alias="AuthenticationUrl")
    """The URL where the customer will sign in to the identity provider. This URL contains the authorize endpoint for
    the Cognito UserPool used in the authentication."""


class GetAuthenticationUrlResponseDict(TypedDict):
    authentication_url: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auth_type import AuthTypeOrStr


class AuthConfig(SdkBaseModel):
    auth_type: Optional[AuthTypeOrStr] = Field(default=UNSET, alias="AuthType")
    """The type of authentication that Connect Customer uses to call the external application endpoint. You must specify
    an authentication type for A2A_SERVER applications. Valid values: API_KEY: Connect Customer sends an API key that is
    stored in the Secrets Manager secret that you specify in CredentialProviderIdentifier. CONNECT_JWT: Connect Customer
    issues a short-lived, signed JSON Web Token (JWT). This authentication type doesn't require a stored credential."""

    credential_provider_identifier: Optional[str] = Field(default=UNSET, alias="CredentialProviderIdentifier")
    """The ARN of the Secrets Manager secret that stores the credentials. The secret must be accessible to Connect
    Customer. You must specify this ARN when AuthType is API_KEY. Don't specify it when AuthType is CONNECT_JWT."""

    audience_override: Optional[str] = Field(default=UNSET, alias="AudienceOverride")
    """The value that Connect Customer uses as the audience (aud) claim of the JSON Web Token (JWT) that it issues. You
    can specify this parameter only when AuthType is CONNECT_JWT. If you don't specify it, the audience is the AccessUrl
    of the application. The value can't contain connect.amazonaws.com."""


class AuthConfigDict(TypedDict):
    auth_type: NotRequired[AuthTypeOrStr]
    credential_provider_identifier: NotRequired[str]
    audience_override: NotRequired[str]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthType(str, Enum):
    """The type of authentication that Connect Customer uses to call the external application endpoint. You must specify
    an authentication type for A2A_SERVER applications. Valid values: API_KEY: Connect Customer sends an API key that is
    stored in the Secrets Manager secret that you specify in CredentialProviderIdentifier. CONNECT_JWT: Connect Customer
    issues a short-lived, signed JSON Web Token (JWT). This authentication type doesn't require a stored credential."""

    API_KEY = "API_KEY"
    CONNECT_JWT = "CONNECT_JWT"

    __str__ = str.__str__


AuthTypeOrStr: TypeAlias = Annotated[AuthType | str, open_enum_validator(AuthType)]

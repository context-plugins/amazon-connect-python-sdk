from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdentityManagementTypeInstanceRequest(str, Enum):
    """The type of identity management for your Connect Customer users."""

    SAML = "SAML"
    CONNECT_MANAGED = "CONNECT_MANAGED"
    EXISTING_DIRECTORY = "EXISTING_DIRECTORY"

    __str__ = str.__str__


IdentityManagementTypeInstanceRequestOrStr: TypeAlias = Annotated[
    IdentityManagementTypeInstanceRequest | str, open_enum_validator(IdentityManagementTypeInstanceRequest)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdentityManagementType(str, Enum):
    """The identity management type."""

    SAML = "SAML"
    CONNECT_MANAGED = "CONNECT_MANAGED"
    EXISTING_DIRECTORY = "EXISTING_DIRECTORY"

    __str__ = str.__str__


IdentityManagementTypeOrStr: TypeAlias = Annotated[
    IdentityManagementType | str, open_enum_validator(IdentityManagementType)
]

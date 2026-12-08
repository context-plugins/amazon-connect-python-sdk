from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdentityManagementTypeInstanceSummary(str, Enum):
    """The identity management type of the instance."""

    SAML = "SAML"
    CONNECT_MANAGED = "CONNECT_MANAGED"
    EXISTING_DIRECTORY = "EXISTING_DIRECTORY"

    __str__ = str.__str__


IdentityManagementTypeInstanceSummaryOrStr: TypeAlias = Annotated[
    IdentityManagementTypeInstanceSummary | str, open_enum_validator(IdentityManagementTypeInstanceSummary)
]

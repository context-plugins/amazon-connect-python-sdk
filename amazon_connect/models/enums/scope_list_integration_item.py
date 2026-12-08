from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopeListIntegrationItem(str, Enum):
    """The scope or boundary of the integration item's applicability."""

    PROFILE = "PROFILE"
    DOMAIN = "DOMAIN"

    __str__ = str.__str__


ScopeListIntegrationItemOrStr: TypeAlias = Annotated[
    ScopeListIntegrationItem | str, open_enum_validator(ScopeListIntegrationItem)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Scope(str, Enum):
    """Indicates whether the application refreshes for each contact or refreshes only with each new browser session."""

    CROSS_CONTACTS = "CROSS_CONTACTS"
    PER_CONTACT = "PER_CONTACT"

    __str__ = str.__str__


ScopeOrStr: TypeAlias = Annotated[Scope | str, open_enum_validator(Scope)]

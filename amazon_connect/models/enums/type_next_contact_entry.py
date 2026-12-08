from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeNextContactEntry(str, Enum):
    """The type of the next contact entry."""

    QUICK_CONNECT = "QUICK_CONNECT"

    __str__ = str.__str__


TypeNextContactEntryOrStr: TypeAlias = Annotated[TypeNextContactEntry | str, open_enum_validator(TypeNextContactEntry)]

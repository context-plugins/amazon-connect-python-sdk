from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceType(str, Enum):
    """The automation answer source type."""

    CONTACT_LENS_DATA = "CONTACT_LENS_DATA"
    GEN_AI = "GEN_AI"

    __str__ = str.__str__


SourceTypeOrStr: TypeAlias = Annotated[SourceType | str, open_enum_validator(SourceType)]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MessageSourceType(str, Enum):
    """The message source type, that is, RAW or TEMPLATE."""

    TEMPLATE = "TEMPLATE"
    RAW = "RAW"

    __str__ = str.__str__


MessageSourceTypeOrStr: TypeAlias = Annotated[MessageSourceType | str, open_enum_validator(MessageSourceType)]

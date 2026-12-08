from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Policy(str, Enum):
    """The redaction output policy that determines which versions of the transcript are stored. Valid values: None |
    RedactedOnly | RedactedAndOriginal."""

    NONE = "None"
    REDACTED_ONLY = "RedactedOnly"
    REDACTED_AND_ORIGINAL = "RedactedAndOriginal"

    __str__ = str.__str__


PolicyOrStr: TypeAlias = Annotated[Policy | str, open_enum_validator(Policy)]

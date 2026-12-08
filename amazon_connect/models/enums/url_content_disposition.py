from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UrlContentDisposition(str, Enum):
    INLINE = "INLINE"
    ATTACHMENT = "ATTACHMENT"

    __str__ = str.__str__


UrlContentDispositionOrStr: TypeAlias = Annotated[
    UrlContentDisposition | str, open_enum_validator(UrlContentDisposition)
]

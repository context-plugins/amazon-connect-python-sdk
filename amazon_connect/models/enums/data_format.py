from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataFormat(str, Enum):
    """The format in which the segment will be exported."""

    CSV = "CSV"
    JSONL = "JSONL"
    ORC = "ORC"

    __str__ = str.__str__


DataFormatOrStr: TypeAlias = Annotated[DataFormat | str, open_enum_validator(DataFormat)]

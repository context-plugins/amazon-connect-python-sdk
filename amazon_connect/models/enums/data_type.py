from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataType(str, Enum):
    """The data type of the sort attribute (e.g., string, number, date)."""

    STRING = "STRING"
    NUMBER = "NUMBER"
    DATE = "DATE"

    __str__ = str.__str__


DataTypeOrStr: TypeAlias = Annotated[DataType | str, open_enum_validator(DataType)]

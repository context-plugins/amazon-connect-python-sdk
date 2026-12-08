from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDataTable(str, Enum):
    """The current status of the data table. One of PUBLISHED or SAVED."""

    PUBLISHED = "PUBLISHED"

    __str__ = str.__str__


StatusDataTableOrStr: TypeAlias = Annotated[StatusDataTable | str, open_enum_validator(StatusDataTable)]

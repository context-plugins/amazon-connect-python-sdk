from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataPullMode(str, Enum):
    """Specifies whether a scheduled flow has an incremental data transfer or a complete data transfer for each flow
    run."""

    INCREMENTAL = "Incremental"
    COMPLETE = "Complete"

    __str__ = str.__str__


DataPullModeOrStr: TypeAlias = Annotated[DataPullMode | str, open_enum_validator(DataPullMode)]

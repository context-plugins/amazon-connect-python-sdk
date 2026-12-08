from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Statistic(str, Enum):
    """The aggregation operation to perform for the calculated attribute."""

    FIRST_OCCURRENCE = "FIRST_OCCURRENCE"
    LAST_OCCURRENCE = "LAST_OCCURRENCE"
    COUNT = "COUNT"
    SUM = "SUM"
    MINIMUM = "MINIMUM"
    MAXIMUM = "MAXIMUM"
    AVERAGE = "AVERAGE"
    MAX_OCCURRENCE = "MAX_OCCURRENCE"
    RECENT_OCCURRENCES = "RECENT_OCCURRENCES"

    __str__ = str.__str__


StatisticOrStr: TypeAlias = Annotated[Statistic | str, open_enum_validator(Statistic)]

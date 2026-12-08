from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameContactMetricResult(str, Enum):
    """The name of the metric that was retrieved. This corresponds to the metric name specified in the request, such as
    POSITION_IN_QUEUE or ESTIMATED_WAIT_TIME."""

    ESTIMATED_WAIT_TIME = "ESTIMATED_WAIT_TIME"
    POSITION_IN_QUEUE = "POSITION_IN_QUEUE"

    __str__ = str.__str__


NameContactMetricResultOrStr: TypeAlias = Annotated[
    NameContactMetricResult | str, open_enum_validator(NameContactMetricResult)
]

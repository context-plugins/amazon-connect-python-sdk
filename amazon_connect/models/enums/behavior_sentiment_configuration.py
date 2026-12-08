from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BehaviorSentimentConfiguration(str, Enum):
    """Controls whether sentiment analysis is applied to the analytics output. Valid values: Enable | Disable."""

    ENABLE = "Enable"
    DISABLE = "Disable"

    __str__ = str.__str__


BehaviorSentimentConfigurationOrStr: TypeAlias = Annotated[
    BehaviorSentimentConfiguration | str, open_enum_validator(BehaviorSentimentConfiguration)
]

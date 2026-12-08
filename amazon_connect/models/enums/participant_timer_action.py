from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParticipantTimerAction(str, Enum):
    """The timer action. Currently only one value is allowed: Unset. It deletes a timer."""

    UNSET = "Unset"

    __str__ = str.__str__


ParticipantTimerActionOrStr: TypeAlias = Annotated[
    ParticipantTimerAction | str, open_enum_validator(ParticipantTimerAction)
]

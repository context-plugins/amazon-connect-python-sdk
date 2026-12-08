from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInitiated(str, Enum):
    INITIATED = "INITIATED"
    PASSED = "PASSED"
    FAILED = "FAILED"
    IN_PROGRESS = "IN_PROGRESS"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusInitiatedOrStr: TypeAlias = Annotated[StatusInitiated | str, open_enum_validator(StatusInitiated)]

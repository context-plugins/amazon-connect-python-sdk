from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceStatus(str, Enum):
    """The state of the instance."""

    CREATION_IN_PROGRESS = "CREATION_IN_PROGRESS"
    ACTIVE = "ACTIVE"
    CREATION_FAILED = "CREATION_FAILED"

    __str__ = str.__str__


InstanceStatusOrStr: TypeAlias = Annotated[InstanceStatus | str, open_enum_validator(InstanceStatus)]

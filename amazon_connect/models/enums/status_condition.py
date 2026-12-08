from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCondition(str, Enum):
    """The status of the flow."""

    PUBLISHED = "PUBLISHED"
    SAVED = "SAVED"

    __str__ = str.__str__


StatusConditionOrStr: TypeAlias = Annotated[StatusCondition | str, open_enum_validator(StatusCondition)]

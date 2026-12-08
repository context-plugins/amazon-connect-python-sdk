from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusContactFlowModule(str, Enum):
    """The status of the flow module."""

    PUBLISHED = "PUBLISHED"
    SAVED = "SAVED"

    __str__ = str.__str__


StatusContactFlowModuleOrStr: TypeAlias = Annotated[
    StatusContactFlowModule | str, open_enum_validator(StatusContactFlowModule)
]

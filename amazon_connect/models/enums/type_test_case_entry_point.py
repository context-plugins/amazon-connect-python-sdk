from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeTestCaseEntryPoint(str, Enum):
    """The type of entry point."""

    VOICE_CALL = "VOICE_CALL"
    CHAT = "CHAT"

    __str__ = str.__str__


TypeTestCaseEntryPointOrStr: TypeAlias = Annotated[
    TypeTestCaseEntryPoint | str, open_enum_validator(TypeTestCaseEntryPoint)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApplicationType(str, Enum):
    """The type of application."""

    STANDARD = "STANDARD"
    SERVICE = "SERVICE"
    MCP_SERVER = "MCP_SERVER"
    A2_A_SERVER = "A2A_SERVER"

    __str__ = str.__str__


ApplicationTypeOrStr: TypeAlias = Annotated[ApplicationType | str, open_enum_validator(ApplicationType)]

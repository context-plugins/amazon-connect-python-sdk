from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApplicationTypeListApplications(str, Enum):
    STANDARD = "STANDARD"
    SERVICE = "SERVICE"
    MCP_SERVER = "MCP_SERVER"
    A2_A_SERVER = "A2A_SERVER"

    __str__ = str.__str__


ApplicationTypeListApplicationsOrStr: TypeAlias = Annotated[
    ApplicationTypeListApplications | str, open_enum_validator(ApplicationTypeListApplications)
]

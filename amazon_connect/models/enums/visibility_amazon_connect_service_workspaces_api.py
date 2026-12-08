from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VisibilityAmazonConnectServiceWorkspacesApi(str, Enum):
    """Controls who can access the workspace. Valid values are: ALL (all users), ASSIGNED (only assigned users and
    routing profiles), and NONE (not visible)."""

    ALL = "ALL"
    ASSIGNED = "ASSIGNED"
    NONE = "NONE"

    __str__ = str.__str__


VisibilityAmazonConnectServiceWorkspacesApiOrStr: TypeAlias = Annotated[
    VisibilityAmazonConnectServiceWorkspacesApi | str, open_enum_validator(VisibilityAmazonConnectServiceWorkspacesApi)
]

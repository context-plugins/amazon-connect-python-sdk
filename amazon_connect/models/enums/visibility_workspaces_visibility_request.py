from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VisibilityWorkspacesVisibilityRequest(str, Enum):
    """The visibility setting for the workspace. Valid values are: ALL (available to all users), ASSIGNED (available
    only to assigned users and routing profiles), and NONE (not visible to any users)."""

    ALL = "ALL"
    ASSIGNED = "ASSIGNED"
    NONE = "NONE"

    __str__ = str.__str__


VisibilityWorkspacesVisibilityRequestOrStr: TypeAlias = Annotated[
    VisibilityWorkspacesVisibilityRequest | str, open_enum_validator(VisibilityWorkspacesVisibilityRequest)
]

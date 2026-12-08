from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContactFlowState(str, Enum):
    """The type of flow."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"

    __str__ = str.__str__


ContactFlowStateOrStr: TypeAlias = Annotated[ContactFlowState | str, open_enum_validator(ContactFlowState)]

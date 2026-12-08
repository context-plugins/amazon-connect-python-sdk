from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeKey(str, Enum):
    """The key of the attribute."""

    CONTACT_AGENT_ID = "ContactAgentId"

    __str__ = str.__str__


AttributeKeyOrStr: TypeAlias = Annotated[AttributeKey | str, open_enum_validator(AttributeKey)]

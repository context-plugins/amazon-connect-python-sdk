from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FieldName(str, Enum):
    """The name of the field on which to sort."""

    INITIATION_TIMESTAMP = "INITIATION_TIMESTAMP"
    SCHEDULED_TIMESTAMP = "SCHEDULED_TIMESTAMP"
    CONNECTED_TO_AGENT_TIMESTAMP = "CONNECTED_TO_AGENT_TIMESTAMP"
    DISCONNECT_TIMESTAMP = "DISCONNECT_TIMESTAMP"
    INITIATION_METHOD = "INITIATION_METHOD"
    CHANNEL = "CHANNEL"
    EXPIRY_TIMESTAMP = "EXPIRY_TIMESTAMP"

    __str__ = str.__str__


FieldNameOrStr: TypeAlias = Annotated[FieldName | str, open_enum_validator(FieldName)]

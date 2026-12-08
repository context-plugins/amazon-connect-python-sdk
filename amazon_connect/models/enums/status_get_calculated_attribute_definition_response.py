from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetCalculatedAttributeDefinitionResponse(str, Enum):
    """Status of the Calculated Attribute creation (whether all historical data has been indexed)."""

    PREPARING = "PREPARING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusGetCalculatedAttributeDefinitionResponseOrStr: TypeAlias = Annotated[
    StatusGetCalculatedAttributeDefinitionResponse | str,
    open_enum_validator(StatusGetCalculatedAttributeDefinitionResponse),
]

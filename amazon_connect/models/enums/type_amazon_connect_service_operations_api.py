from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonConnectServiceOperationsApi(str, Enum):
    """The type of the AI agent. The valid value is THIRD_PARTY."""

    THIRD_PARTY = "THIRD_PARTY"

    __str__ = str.__str__


TypeAmazonConnectServiceOperationsApiOrStr: TypeAlias = Annotated[
    TypeAmazonConnectServiceOperationsApi | str, open_enum_validator(TypeAmazonConnectServiceOperationsApi)
]

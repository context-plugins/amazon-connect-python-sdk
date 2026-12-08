from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonConnectServiceCalculatedAttributesApi(str, Enum):
    """The type of logical relationship between the dimensions of the Filter group."""

    ALL = "ALL"
    ANY = "ANY"
    NONE = "NONE"

    __str__ = str.__str__


TypeAmazonConnectServiceCalculatedAttributesApiOrStr: TypeAlias = Annotated[
    TypeAmazonConnectServiceCalculatedAttributesApi | str,
    open_enum_validator(TypeAmazonConnectServiceCalculatedAttributesApi),
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValueTypeAmazonConnectServiceValuesApi(str, Enum):
    """The value's value type."""

    TEXT = "TEXT"
    NUMBER = "NUMBER"
    BOOLEAN = "BOOLEAN"
    TEXT_LIST = "TEXT_LIST"
    NUMBER_LIST = "NUMBER_LIST"

    __str__ = str.__str__


ValueTypeAmazonConnectServiceValuesApiOrStr: TypeAlias = Annotated[
    ValueTypeAmazonConnectServiceValuesApi | str, open_enum_validator(ValueTypeAmazonConnectServiceValuesApi)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QuickConnectTypeAmazonConnectServiceContactsApi(str, Enum):
    """The type of the quick connect."""

    USER = "USER"
    QUEUE = "QUEUE"
    PHONE_NUMBER = "PHONE_NUMBER"
    FLOW = "FLOW"

    __str__ = str.__str__


QuickConnectTypeAmazonConnectServiceContactsApiOrStr: TypeAlias = Annotated[
    QuickConnectTypeAmazonConnectServiceContactsApi | str,
    open_enum_validator(QuickConnectTypeAmazonConnectServiceContactsApi),
]

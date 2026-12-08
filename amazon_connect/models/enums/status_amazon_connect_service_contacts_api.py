from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonConnectServiceContactsApi(str, Enum):
    """Status of the attachment reference type."""

    AVAILABLE = "AVAILABLE"
    DELETED = "DELETED"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    PROCESSING = "PROCESSING"
    FAILED = "FAILED"
    DRAFTING = "DRAFTING"

    __str__ = str.__str__


StatusAmazonConnectServiceContactsApiOrStr: TypeAlias = Annotated[
    StatusAmazonConnectServiceContactsApi | str, open_enum_validator(StatusAmazonConnectServiceContactsApi)
]

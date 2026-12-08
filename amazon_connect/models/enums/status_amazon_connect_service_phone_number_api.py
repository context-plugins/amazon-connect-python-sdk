from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonConnectServicePhoneNumberApi(str, Enum):
    """The status."""

    CLAIMED = "CLAIMED"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonConnectServicePhoneNumberApiOrStr: TypeAlias = Annotated[
    StatusAmazonConnectServicePhoneNumberApi | str, open_enum_validator(StatusAmazonConnectServicePhoneNumberApi)
]

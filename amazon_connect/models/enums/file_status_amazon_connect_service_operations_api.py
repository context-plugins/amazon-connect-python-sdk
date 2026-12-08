from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileStatusAmazonConnectServiceOperationsApi(str, Enum):
    """The current status of the attached file. Valid values: PROCESSING | APPROVED | REJECTED | FAILED."""

    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    PROCESSING = "PROCESSING"
    FAILED = "FAILED"
    DRAFTING = "DRAFTING"

    __str__ = str.__str__


FileStatusAmazonConnectServiceOperationsApiOrStr: TypeAlias = Annotated[
    FileStatusAmazonConnectServiceOperationsApi | str, open_enum_validator(FileStatusAmazonConnectServiceOperationsApi)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUploadJobItem(str, Enum):
    """The current status of the upload job."""

    CREATED = "CREATED"
    IN_PROGRESS = "IN_PROGRESS"
    PARTIALLY_SUCCEEDED = "PARTIALLY_SUCCEEDED"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusUploadJobItemOrStr: TypeAlias = Annotated[StatusUploadJobItem | str, open_enum_validator(StatusUploadJobItem)]

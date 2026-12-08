from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReasonUploadJobItem(str, Enum):
    """The reason for the current status of the upload job."""

    VALIDATION_FAILURE = "VALIDATION_FAILURE"
    INTERNAL_FAILURE = "INTERNAL_FAILURE"

    __str__ = str.__str__


StatusReasonUploadJobItemOrStr: TypeAlias = Annotated[
    StatusReasonUploadJobItem | str, open_enum_validator(StatusReasonUploadJobItem)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttachedFileInvalidRequestExceptionReason(str, Enum):
    """Reason why the StartAttachedFiledUpload request was invalid."""

    INVALID_FILE_SIZE = "INVALID_FILE_SIZE"
    INVALID_FILE_TYPE = "INVALID_FILE_TYPE"
    INVALID_FILE_NAME = "INVALID_FILE_NAME"

    __str__ = str.__str__


AttachedFileInvalidRequestExceptionReasonOrStr: TypeAlias = Annotated[
    AttachedFileInvalidRequestExceptionReason | str, open_enum_validator(AttachedFileInvalidRequestExceptionReason)
]

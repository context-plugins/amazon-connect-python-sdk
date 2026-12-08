from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttachedFileServiceQuotaExceededExceptionReason(str, Enum):
    """Total file size of all files or total number of files exceeds the service quota"""

    TOTAL_FILE_SIZE_EXCEEDED = "TOTAL_FILE_SIZE_EXCEEDED"
    TOTAL_FILE_COUNT_EXCEEDED = "TOTAL_FILE_COUNT_EXCEEDED"

    __str__ = str.__str__


AttachedFileServiceQuotaExceededExceptionReasonOrStr: TypeAlias = Annotated[
    AttachedFileServiceQuotaExceededExceptionReason | str,
    open_enum_validator(AttachedFileServiceQuotaExceededExceptionReason),
]

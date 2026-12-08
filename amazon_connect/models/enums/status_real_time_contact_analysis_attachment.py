from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRealTimeContactAnalysisAttachment(str, Enum):
    """Status of the attachment."""

    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    IN_PROGRESS = "IN_PROGRESS"

    __str__ = str.__str__


StatusRealTimeContactAnalysisAttachmentOrStr: TypeAlias = Annotated[
    StatusRealTimeContactAnalysisAttachment | str, open_enum_validator(StatusRealTimeContactAnalysisAttachment)
]

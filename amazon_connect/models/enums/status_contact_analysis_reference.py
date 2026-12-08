from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusContactAnalysisReference(str, Enum):
    """Status of the contact analysis reference type."""

    AVAILABLE = "AVAILABLE"
    DELETED = "DELETED"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    PROCESSING = "PROCESSING"
    FAILED = "FAILED"
    DRAFTING = "DRAFTING"

    __str__ = str.__str__


StatusContactAnalysisReferenceOrStr: TypeAlias = Annotated[
    StatusContactAnalysisReference | str, open_enum_validator(StatusContactAnalysisReference)
]

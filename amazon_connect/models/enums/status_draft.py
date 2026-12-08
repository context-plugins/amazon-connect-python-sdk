from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDraft(str, Enum):
    """The status of the contact evaluation."""

    DRAFT = "DRAFT"
    SUBMITTED = "SUBMITTED"
    REVIEW_REQUESTED = "REVIEW_REQUESTED"
    UNDER_REVIEW = "UNDER_REVIEW"

    __str__ = str.__str__


StatusDraftOrStr: TypeAlias = Annotated[StatusDraft | str, open_enum_validator(StatusDraft)]

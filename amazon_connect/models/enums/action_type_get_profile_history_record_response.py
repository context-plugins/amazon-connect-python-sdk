from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionTypeGetProfileHistoryRecordResponse(str, Enum):
    """The action type of the profile history record."""

    ADDED_PROFILE_KEY = "ADDED_PROFILE_KEY"
    DELETED_PROFILE_KEY = "DELETED_PROFILE_KEY"
    CREATED = "CREATED"
    UPDATED = "UPDATED"
    INGESTED = "INGESTED"
    DELETED_BY_CUSTOMER = "DELETED_BY_CUSTOMER"
    EXPIRED = "EXPIRED"
    MERGED = "MERGED"
    DELETED_BY_MERGE = "DELETED_BY_MERGE"

    __str__ = str.__str__


ActionTypeGetProfileHistoryRecordResponseOrStr: TypeAlias = Annotated[
    ActionTypeGetProfileHistoryRecordResponse | str, open_enum_validator(ActionTypeGetProfileHistoryRecordResponse)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionTypeDomainsProfilesHistoryRecordsRequest(str, Enum):
    """Applies a filter to include profile history records only with the specified ActionType value in the response."""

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


ActionTypeDomainsProfilesHistoryRecordsRequestOrStr: TypeAlias = Annotated[
    ActionTypeDomainsProfilesHistoryRecordsRequest | str,
    open_enum_validator(ActionTypeDomainsProfilesHistoryRecordsRequest),
]
